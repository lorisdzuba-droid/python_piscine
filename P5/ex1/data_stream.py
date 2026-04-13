# noqa

# !/usr/bin/env python3

from typing import Any, List, Dict, Union, Optional
from abc import ABC, abstractmethod


class DataStream(ABC):
    """Generic class that does nothing other then initialise.

    Args:
        ABC (class): abstract class
    """

    def __init__(self, stream_id: str = "", type: str = "") -> None:
        """Initialise.

        Args:
            stream_id (str, optional): _description_. Defaults to None.
            type (str, optional): _description_. Defaults to None.
        """
        self.stream_id = stream_id
        self.type = type
        self.count = 0
        self.sum = 0
        self.filt = 0

    @abstractmethod
    def process_batch(self, data_batch: List[Any]) -> str:
        """Do nothing.

        Args:
            data_batch (List[Any]): batch of data

        Returns:
            str: None
        """
        pass

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Return a list.

        Args:
            data_batch (List[Any]): batch of data
            criteria (Optional[str], optional): high.
            Defaults to None.

        Returns:
            List[Any]: generic list
        """
        return [("DataStream is the best")]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Get stats.

        Returns:
            Dict[str, Union[str, int, float]]: give stats
        """
        return {"str": "no stat", "count": "no count"}


class SensorStream(DataStream):
    """Process sensor data.

    Args:
        DataStream (_type_): Mother
    """

    def process_batch(self, data_batch: List[Any]) -> str:
        """If a data in the list is a list process it.

        Args:
            data_batch (List[Any]): data

        Returns:
            str: printable informations
        """
        try:
            for data in data_batch:
                if isinstance(data, list):
                    temp, hum, pres = data
                    int(temp)
                    int(hum)
                    int(pres)
                    self.sum += temp
                    self.count += 3
            return (f"Processing sensor batch: \
[temp:{temp}, humidity:{hum}, pressure: {pres}]")  # type: ignore
        except Exception as e:
            print({e})
            return ("Batch not processed")

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter tu count the occurences of extrems values.

        Args:
            data_batch (List[Any]): data
            criteria (Optional[str], optional): high. Defaults to None.

        Returns:
            List[Any]: self.filt
        """
        try:
            if criteria == 'high':
                for data in data_batch:
                    if isinstance(data, list):
                        temp, hum, pres = data
                        int(temp)
                        int(hum)
                        int(pres)
                        if temp > 40 or temp < -10:
                            self.filt += 1
                        if hum > 100:
                            self.filt += 1
                        if pres > 1080:
                            self.filt += 1
            return [self.filt]
        except Exception as e:
            print(e)
            return [self.filt]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Count data and calculate average temp.

        Returns:
            Dict[str, Union[str, int, float]]: a string and a count
        """
        if self.count > 0:
            avg_tmp = self.sum/(self.count / 3)
        else:
            avg_tmp = 0
        return {'stats': f"Sensor analysis: {self.count} "
                f"reading processed, avg temp:"
                f" {avg_tmp}°C", 'count': self.count}


class TransactionStream(DataStream):
    """Manipulate data that are transaction.

    Args:
        DataStream (_type_): data
    """

    def process_batch(self, data_batch: List[Any]) -> str:
        """Process data that are in a dict.

        Args:
            data_batch (List[Any]): data

        Returns:
            str: formated informations
        """
        try:
            for data in data_batch:
                if isinstance(data, dict):
                    trans = []
                    for action, amount in data.items():
                        self.count += len(amount)
                        self.sum += sum([(amt *
                                          (-1 if action == "sell" else 1))
                                        for amt in amount])
                        trans.append((action, amount))
                        formated = [f"{action}:{amount}"
                                    for action, amount in trans]
            return (f"Processing transaction batch: "
                    f"{', '.join(formated)}")  # type: ignore
        except Exception as e:
            print({e})
            return "Error"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter count the occurences of transactions over 100.

        Args:
            data_batch (List[Any]): data
            criteria (Optional[str], optional): high. Defaults to None.

        Returns:
            List[Any]: self.filt
        """
        try:
            if criteria == 'high':
                for data in data_batch:
                    if isinstance(data, dict):
                        for action, amount in data.items():
                            self.filt += len([amt for amt
                                              in amount if amt > 100])
                            str(action)
            return [self.filt]
        except Exception as e:
            print(e)
            return ["Error"]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Get stats.

        Returns:
            Dict[str, Union[str, int, float]]: self.count
        """
        return ({'stats': f"Transaction analysis: {self.count} operations, "
                          f"net flow: {'+' if self.sum > 0 else ''}"
                          f"{self.sum} units", 'count': self.count})


class EventStream(DataStream):
    """Manipulate log events.

    Args:
        DataStream (_type_): data
    """

    def process_batch(self, data_batch: List[Any]) -> str:
        """Process data in the list that are tuple.

        Args:
            data_batch (List[Any]): data

        Returns:
            str: informations
        """
        try:
            for data in data_batch:
                if isinstance(data, tuple):
                    data = list(data)
                    self.count += len(data)
                    self.sum += len([event for event in
                                     data if event == 'error'])
            return (f"Processing event batch: "
                    f"[{', '.join(data)}]")  # type: ignore
        except Exception as e:
            print(e)
            return "Error"

    def filter_data(self, data_batch: List[Any],
                    criteria: Optional[str] = None) -> List[Any]:
        """Filter Events that are critical.

        Args:
            data_batch (List[Any]): data
            criteria (Optional[str], optional): high. Defaults to None.

        Returns:
            List[Any]: self.filt
        """
        try:
            for data in data_batch:
                if isinstance(data, tuple):
                    data = list(data)
                    if criteria == 'high':
                        self.filt += len({event for event
                                          in data if event == 'critical'})
            return [self.filt]
        except Exception as e:
            print(e)
            return ["Error"]

    def get_stats(self) -> Dict[str, Union[str, int, float]]:
        """Get stats.

        Returns:
            Dict[str, Union[str, int, float]]: stats
        """
        return ({'stats': f"Event analysis: {self.count} events,"
                 f"{self.sum} error detected", 'count': self.count})


class StreamProcessor():
    """Polymorphe that can process any data."""

    @staticmethod
    def polymorphic(data_batch: list[Any]) -> list[Any]:
        """Process any data.

        Args:
            data_batch (_type_): data

        Returns:
            _type_: list of result
        """
        result = []
        e = EventStream()
        s = SensorStream()
        t = TransactionStream()
        e.process_batch(data_batch)
        s.process_batch(data_batch)
        t.process_batch(data_batch)
        result.append(f"- Event data: "
                      f"{e.get_stats()['count']} events processed")
        result.append(f"- Sensor data: "
                      f"{s.get_stats()['count']} readings processed")
        result.append(f"- Transaction data: "
                      f"{t.get_stats()['count']} operations processed")
        return result

    @staticmethod
    def filtering(data_batch: list[Any]) -> str:
        """Filter any data on high criteria.

        Args:
            data_batch (_type_): data

        Returns:
            _type_: string of all critical data counts
        """
        result = "Filtered results: "
        e = EventStream()
        s = SensorStream()
        t = TransactionStream()
        e.filter_data(data_batch, "high")
        s.filter_data(data_batch, "high")
        t.filter_data(data_batch, "high")
        if e.filt > 0:
            result += f"{e.filt} critical sensor alerts"
        if t.filt > 0:
            result += f" {t.filt} large transactions"
        if s.filt > 0:
            result += f" {s.filt} anormal reading"
        if s.filt == 0 and t.filt == 0 and e.filt == 0:
            result += "Nothing to report"
        return result


def test():
    """Test."""
    data_batch = [[10, 25, 35], {'buy': [75, 10], 'sell': [1000, 10]},
                  ("login", "error", "error", "critical")]
    print("=== CODE NEXUS - POLYMORPHIC STREAM SYSTEM ===\n")
    print("Initializing Sensor Stream...")
    sensor_001 = SensorStream("SENSOR_001", "Environmental Data")
    print(f"Stream ID: {sensor_001.stream_id}, Type: {sensor_001.type}")
    print(sensor_001.process_batch(data_batch))
    print(sensor_001.get_stats()['stats'])
    print("\nInitializing Transaction Stream...")
    trans_001 = TransactionStream('TRANS_001', "Financial Data")
    print(f"Stream ID: {trans_001.stream_id}, Type: {trans_001.type}")
    print(trans_001.process_batch(data_batch))
    print(trans_001.get_stats()['stats'])
    print("\nInitializing Event Stream...")
    event_001 = EventStream("EVENT_001", "System Events")
    print(f"Stream ID: {event_001.stream_id}, Type: {event_001.type}")
    print(event_001.process_batch(data_batch))
    print(event_001.get_stats()['stats'])
    print("\n=== Polymorphic Stream Processing ===")
    print("Processing mixed stream types through unified interface...\n")
    print("Batch 1 Results:")
    poly = StreamProcessor.polymorphic(data_batch)
    for stat in poly:
        print(stat)
    print("\nStream filtering active: High-priority data only")
    print(StreamProcessor.filtering(data_batch))
    print("\nAll streams processed successfully. Nexus throughput optimal.")


if __name__ == "__main__":
    test()
