import json
import csv
import io
import time
from abc import ABC, abstractmethod
from typing import Any, List, Dict, Union, Optional, Protocol, Collection
from typing import runtime_checkable


@runtime_checkable
class ProcessingStage(Protocol):
    """
    Duck-typing interface for pipeline stages.
    """
    def process(self, data: Any) -> Any:
        ...


class ProcessingPipeline(ABC):
    """
    Abstract base for pipelines AND adapters.
    """

    def __init__(self, pipeline_id: str = "default") -> Optional[None]:
        self.pipeline_id = pipeline_id
        self.stages: List[ProcessingStage] = []
        self._metrics: Dict[str, Any] = {
            "pipeline_id": pipeline_id,
            "runs":        0,
            "processed":   0,
            "errors":      0,
            "total_ms":    0.0,
        }

    @abstractmethod
    def process(self, data: Any) -> Union[str, Any]:
        """Abstract."""
        ...

    @abstractmethod
    def run(self, data: Any) -> Any:
        """Execute the full pipeline on data."""
        ...

    def add_stage(self, stage: ProcessingStage) -> "ProcessingPipeline":
        """
        Add a stage and return self — enables method chaining:
            pipeline.add_stage(InputStage()).add_stage(TransformStage())
        Also validates duck typing: stage must have process().
        """
        if not isinstance(stage, ProcessingStage):
            raise TypeError(
                f"{stage.__class__.__name__} must have a process() method "
                f"to act as a ProcessingStage."
            )
        self.stages.append(stage)
        return self

    def _run_stage(self, stage: ProcessingStage, data: Any) -> Any:
        """
        Runs one stage safely:
        """
        start = time.perf_counter()
        result = data
        try:
            result = stage.process(data)
            self._metrics["processed"] += 1
        except Exception as exc:
            self._metrics["errors"] += 1
            print(f"  [WARN] {self.pipeline_id} › "
                  f"{stage.__class__.__name__} failed: {exc} "
                  f"(data passed through unchanged)")
        finally:
            elapsed_ms = (time.perf_counter() - start) * 1000
            self._metrics["total_ms"] += elapsed_ms
        return result

    def get_metrics(self) -> Dict[str, Any]:
        avg = (self._metrics["total_ms"] /
               max(self._metrics["processed"] + self._metrics["errors"], 1))
        return {**self._metrics, "avg_ms_per_stage": round(avg, 4)}


class InputStage:
    """
    Stage 1 — Validates and normalises raw input.
    """
    def process(self, data: Any) -> Any:
        if data is None:
            raise ValueError("InputStage: received None — data is required")
        if isinstance(data, str):
            data = data.strip()
            if not data:
                raise ValueError("InputStage: empty string after stripping")
        return {"raw": data, "stage": "input", "valid": True}


class TransformStage:
    """
    Stage 2 — Enriches and reshapes validated data.
    """
    def process(self, data: Any) -> Any:
        if not isinstance(data, dict):
            raise TypeError(
                f"TransformStage expects dict, got {type(data).__name__}. "
                "Did InputStage run first?"
            )
        return {
            **data,
            "stage":       "transform",
            "processed":   True,
            "length":      len(str(data.get("raw", ""))),
            "upper":       str(data.get("raw", "")).upper(),
            "timestamp_ms": round(time.time() * 1000),
        }


class OutputStage:
    """
    Stage 3 — Finalises data for delivery.
    """
    def process(self, data: Any) -> Any:
        if not isinstance(data, dict):
            return {"output": data, "stage": "output", "ready": True}
        return {**data, "stage": "output", "ready": True}


class BrokenStage:
    """
    Intentionally broken stage — used to demonstrate error recovery.
    """
    def process(self, data: Any) -> Any:
        raise RuntimeError("BrokenStage: simulated processing failure!")


class JSONAdapter(ProcessingPipeline):
    """
    Pipeline + Adapter: processes data through stages, then serialises to JSON.
    Inherits ProcessingPipeline → must implement run().
    Overrides process() for JSON-specific formatting.
    """

    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)
        self.add_stage(InputStage()) \
            .add_stage(TransformStage()) \
            .add_stage(OutputStage())

    def run(self, data: Any) -> Any:
        """Run all stages, then format as JSON string."""
        result = data
        for stage in self.stages:
            result = self._run_stage(stage, result)
        self._metrics["runs"] += 1
        return self.process(result)

    def process(self, data: Any) -> Union[str, Any]:
        """Format-specific override: serialise to JSON."""
        try:
            return json.dumps(
                {"pipeline": self.pipeline_id, "payload": data},
                indent=2,
                default=str
            )
        except Exception as exc:
            return json.dumps({"pipeline": self.pipeline_id,
                               "error": str(exc)})


class CSVAdapter(ProcessingPipeline):
    """
    Pipeline + Adapter: processes data, then formats as CSV.
    Inherits ProcessingPipeline → must implement run().
    Overrides process() for CSV-specific formatting.
    """

    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)
        self.add_stage(InputStage()) \
            .add_stage(TransformStage()) \
            .add_stage(OutputStage())

    def run(self, data: Any) -> Any:
        """Run all stages, then format as CSV string."""
        result = data
        for stage in self.stages:
            result = self._run_stage(stage, result)
        self._metrics["runs"] += 1
        return self.process(result)

    def process(self, data: Any) -> Union[str, Any]:
        """Format-specific override: serialise to CSV row."""
        if not isinstance(data, dict):
            return str(data)
        buf = io.StringIO()
        flat = {k: str(v) for k, v in data.items()}
        writer = csv.DictWriter(buf, fieldnames=flat.keys())
        writer.writeheader()
        writer.writerow(flat)
        return buf.getvalue()


class StreamAdapter(ProcessingPipeline):
    """
    Pipeline + Adapter: processes data and accumulates into a streaming buffer.
    Inherits ProcessingPipeline → must implement run().
    Overrides process() for stream-specific handling.
    """

    def __init__(self, pipeline_id: str) -> None:
        super().__init__(pipeline_id)
        self.buffer: List[Any] = []
        self.add_stage(InputStage()) \
            .add_stage(TransformStage()) \
            .add_stage(OutputStage())

    def run(self, data: Any) -> Any:
        """Run all stages, then emit as stream record."""
        result = data
        for stage in self.stages:
            result = self._run_stage(stage, result)
        self._metrics["runs"] += 1
        return self.process(result)

    def process(self, data: Any) -> Union[str, Any]:
        """Format-specific override: buffer and wrap as stream record."""
        self.buffer.append(data)
        return {
            "stream_id": self.pipeline_id,
            "sequence":  len(self.buffer),
            "buffered":  len(self.buffer),
            "latest":    data,
        }

    def flush(self) -> List[Any]:
        """Drain the buffer and return all accumulated records."""
        records = self.buffer.copy()
        self.buffer.clear()
        return records


class NexusManager:
    """
    Manages and orchestrates multiple ProcessingPipeline instances.

    Because all adapters also inherit ProcessingPipeline, NexusManager
    can treat them all uniformly — calling .run(data) on any of them.
    That's polymorphism: one interface, many behaviours.
    """

    def __init__(self) -> None:
        self.pipelines:     Dict[str, ProcessingPipeline] = {}
        self._global: Dict[str, Any] = {
            "total_runs":    0,
            "total_errors":  0,
            "total_ms":      0.0,
        }

    def register(self, name: str,
                 pipeline: ProcessingPipeline) -> "NexusManager":
        """Register a named pipeline. Returns self for chaining."""
        if not isinstance(pipeline, ProcessingPipeline):
            raise TypeError("Only ProcessingPipeline "
                            "subclasses can be registered.")
        self.pipelines[name] = pipeline
        return self

    def run_chain(self, names: List[str], data: Any) -> Any:
        """
        Pipeline chaining: runs each named pipeline in order.
        Output of pipeline[i] becomes input of pipeline[i+1].

        Error recovery: if one pipeline fails entirely, the manager
        logs it, increments error count, and continues the chain
        with the last good result.
        """
        result = data
        for name in names:
            pipeline = self.pipelines.get(name)
            if pipeline is None:
                raise KeyError(f"NexusManager: pipeline "
                               f"'{name}' not registered.")

            start = time.perf_counter()
            try:
                result = pipeline.run(result)
                self._global["total_runs"] += 1
            except Exception as exc:
                self._global["total_errors"] += 1
                print(f"  [ERROR] NexusManager: pipeline "
                      f"'{name}' crashed: {exc}")
            finally:
                self._global["total_ms"] += (time.perf_counter() -
                                             start) * 1000
        return result

    def run_all(self, data: Any) -> Dict[str, Any]:
        """
        Run every registered pipeline on the SAME input.
        Demonstrates polymorphism: all pipelines share the run() interface,
        each producing a different output format.
        """
        results = {}
        for name, pipeline in self.pipelines.items():
            start = time.perf_counter()
            try:
                results[name] = pipeline.run(data)
                self._global["total_runs"] += 1
            except Exception as exc:
                results[name] = f"ERROR: {exc}"
                self._global["total_errors"] += 1
            finally:
                self._global["total_ms"] += (time.perf_counter() -
                                             start) * 1000
        return results

    def report(self) -> Dict[str, Any]:
        """Aggregate performance stats across all managed pipelines."""
        per_pipeline = {
            name: p.get_metrics()
            for name, p in self.pipelines.items()
        }
        avg = (self._global["total_ms"] /
               max(self._global["total_runs"], 1))
        return {
            "global": {**self._global, "avg_ms_per_run": round(avg, 4)},
            "per_pipeline": per_pipeline,
        }


def section(n: int, title: str) -> None:

    print(f"\n===  DEMO {n}: {title}  ===\n")


def main():
    print("\n=== CODE NEXUS - ENTERPRISE PIPELINE SYSTEM ===\n")

    section(1, "DUCK TYPING — Protocol verification")

    stages = [InputStage(), TransformStage(), OutputStage(), BrokenStage()]
    for s in stages:
        qualifies = isinstance(s, ProcessingStage)
        print(f"  {s.__class__.__name__:<20} "
              f"implements ProcessingStage: {qualifies}")

    print("\n  Attempting to add a non-stage object to a pipeline...")
    adapter = JSONAdapter("duck-test")
    try:
        adapter.add_stage("not a stage")   # type: ignore
    except TypeError as e:
        print(f"  [TypeError caught] ✓ {e}")

    section(2, "ADAPTERS INHERIT PIPELINEPIPELINE — each formats differently")

    json_pipe = JSONAdapter("json-pipe")
    csv_pipe = CSVAdapter("csv-pipe")
    stream_pipe = StreamAdapter("stream-pipe")

    input_data = "  Hello, Nexus!  "

    print(f"\n  Input: {repr(input_data)}\n")

    json_out = json_pipe.run(input_data)
    csv_out = csv_pipe.run(input_data)
    stream_out = stream_pipe.run(input_data)

    print(f"  [JSONAdapter] output type: {type(json_out).__name__}")
    print(json_out)

    print(f"\n  [CSVAdapter] output type: {type(csv_out).__name__}")
    print(f"  {csv_out}")

    print(f"\n  [StreamAdapter] output type: {type(stream_out).__name__}")
    print(f"  {stream_out}")

    section(3, "ERROR RECOVERY — BrokenStage in the middle of a chain")

    recovery_pipe = JSONAdapter("recovery-pipe")
    recovery_pipe.stages = [InputStage(), BrokenStage(), OutputStage()]

    print("\n  Stages: InputStage → BrokenStage → OutputStage")
    print("  Running with input: 'resilience test'\n")

    result = recovery_pipe.run("resilience test")
    m = recovery_pipe.get_metrics()

    print("\n  Pipeline survived? YES")
    print(f"  Errors recorded in metrics: {m['errors']}")
    print(f"  Successful stages:          {m['processed']}")
    print(f"  Final output (JSON):\n{result}")

    section(4, "NEXUSMANAGER — polymorphic run_all on same input")

    nexus = NexusManager()
    nexus.register("json",   JSONAdapter("mgr-json")) \
         .register("csv",    CSVAdapter("mgr-csv")) \
         .register("stream", StreamAdapter("mgr-stream"))

    all_results = nexus.run_all("polymorphism demo")

    for name, output in all_results.items():
        print(f"\n  [{name}] → {output}...")

    section(5, "PIPELINE CHAINING — output of one feeds into the next")

    nexus2 = NexusManager()
    nexus2.register("step1", JSONAdapter("chain-step1")) \
          .register("step2", CSVAdapter("chain-step2")) \
          .register("step3", StreamAdapter("chain-step3"))

    print("\n  Chain: JSONAdapter → CSVAdapter → StreamAdapter")
    print("  Input: 'chained input data'\n")

    chained = nexus2.run_chain(["step1", "step2", "step3"],
                               "chained input data")
    print(f"  Chained output (Stream of CSV of JSON):\n  {chained}")

    section(6, "PERFORMANCE MONITORING — global + per-pipeline report")

    for word in ["alpha", "beta", "gamma", "delta"]:
        nexus.run_all(word)

    report = nexus.report()
    g = report["global"]
    print("\n  Global stats:")
    print(f"    Total runs     : {g['total_runs']}")
    print(f"    Total errors   : {g['total_errors']}")
    print(f"    Total time(ms) : {g['total_ms']:.4f}")
    print(f"    Avg ms/run     : {g['avg_ms_per_run']}")

    print("\n  Per-pipeline breakdown:")
    for pipe_name, m in report["per_pipeline"].items():
        print(f"    {pipe_name:<10} runs={m['runs']}  "
              f"processed={m['processed']}  "
              f"errors={m['errors']}  "
              f"avg_ms={m['avg_ms_per_stage']}")

    a: Collection = ["end"]
    a[0] = "end"


if __name__ == "__main__":
    main()
