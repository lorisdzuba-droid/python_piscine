# noqa
# 1/usr/bin/env python3

from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    """Parent class.

    Args:
        ABC (_type_): Abstract

    """

    @abstractmethod
    def process(self, data: Any) -> str:
        """Abstract methode.

        Args:
            data (Any): data

        Returns:
            str: data processed
        """
        ...

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Abstract methode.

        Args:
            data (Any): data

        Returns:
            bool: valide or not
        """
        ...

    def format_output(self, result: str) -> str:
        """Format fonction for all the child classes.

        Args:
            result (str): string

        Returns:
            str: string formated
        """
        return "Output: " + result


class NumericProcessor(DataProcessor):
    """Process numbers.

    Args:
        DataProcessor (class): parent class of all 3 processors
    """

    def process(self, data: Any) -> str:
        """Process numbers and does the sum and average.

        Args:
            data (Any): ints

        Returns:
            str: a string with stats
        """
        if isinstance(data, list):
            if len(data) > 0:
                return (f"Processed {len(data)} "
                        f"numeric values, sum={sum(data)}"
                        f", avg={sum(data)/len(data)}")
        return (f"Processed 1 numeric values, sum={data}, avg={data}")

    def validate(self, data: Any) -> bool:
        """Validate.

        by checking it an int

        Args:
            data (Any): data

        Returns:
            bool: valide or not
        """
        if isinstance(data, list):
            if len(data) == 0:
                return False
            for item in data:
                if isinstance(item, int):
                    ...
                else:
                    return False
            return True
        elif isinstance(data, int):
            return True
        else:
            return False

    def format_output(self, result: str) -> str:
        """Format the output.

        Args:
            result (str): string from process

        Returns:
            str: foramted string
        """
        return (super().format_output(result))


class TextProcessor(DataProcessor):
    """Process Text.

    Args:
        DataProcessor (class): parent class of all 3 processors
    """

    def process(self, data: Any) -> str:
        """Count characters and words in a string.

        Args:
            data (Any): a string

        Returns:
            str: a string with stats about data
        """
        words = 0
        char = 0
        for phrase in data:
            char += len(phrase)
            words += len(phrase.split())
        return (f"Processed text: {char} characters, {words} words")

    def validate(self, data: Any) -> bool:
        """Validate.

        by checking it is a string and also not a log

        Args:
            data (Any): data to check

        Returns:
            bool: if it's valide
        """
        a = LogProcessor()
        if a.validate(data) == 1:
            return False
        if isinstance(data, list):
            if len(data) == 0:
                return False
            for phrase in data:
                if isinstance(phrase, str):
                    pass
                else:
                    return False
            return True
        elif isinstance(data, str):
            return True
        else:
            return False

    def format_output(self, result: str) -> str:
        """Format the output.

        Args:
            result (str): string with stats about the text

        Returns:
            str: the info formated
        """
        return super().format_output(result)


class LogProcessor(DataProcessor):
    """Process log message.

    Args:
        DataProcessor (class): parent class of all 3 processors
    """

    def process(self, data: Any) -> str:
        """Split the log message and add decorator.

        Args:
            data (Any): _description_

        Returns:
            str: _description_
        """
        try:
            if isinstance(data, str):
                parts = data.split(':')
                start, message = parts
                return f"[ALERT] {start} level detecte: {message}"
            elif isinstance(data, list):
                for log in data:
                    parts = log.split(':')
                    start, message = parts
                    return f"[ALERT] {start} level detecte: {message}"
            return "Error"
        except Exception as e:
            print({e})
            return "Error"

    def validate(self, data: Any) -> bool:
        """Validate that data is a log message.

        by checking for the ':' and a
        start word that matches the log list

        Args:
            data (Any): log message

        Returns:
            bool: validate a log message
        """
        if isinstance(data, list):
            if len(data) > 0:
                for log in data:
                    if isinstance(log, str):
                        parts = log.split(':', 1)
                        if len(parts) == 2:
                            level, message = parts
                            if level in \
                               ["DEBUG", "INFO", "WARNING",
                                "ERROR", "CRITICAL"]\
                                    and message != "":
                                pass
                            else:
                                return False
                        else:
                            return False
                    else:
                        return False
                return True
            else:
                return False
        elif isinstance(data, str):
            parts = data.split(':', 1)
            if len(parts) == 2:
                level, message = parts
                if level in ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] \
                   and message != "":
                    return True
            return False
        return False

    def format_output(self, result: str) -> str:
        """Format the output.

        Args:
            result (str): a message from .process

        Returns:
            str: a message formated
        """
        return super().format_output(result)


if __name__ == "__main__":
    a = NumericProcessor()
    b = TextProcessor()
    c = LogProcessor()

    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")
    print("Initializing Numeric Processor...")
    num = [1, 2, 3, 4, 5]
    print(f"Processing data: {num}")
    if a.validate(num) == 1:
        result = a.process(num)
        if result is not None:
            print(a.format_output(result))
    else:
        print("IMPOSSIBLE VALIDATION FAILED")
    print("\nInitializing Text Processor...")
    text = ["Hello Nexus World"]
    print(f"Processing data: {text}")
    if b.validate(text) == 1:
        print(b.format_output(b.process(text)))
    else:
        print("IMPOSSIBLE VALIDATION FAILED")
    print("\nInitializing Log Processor...")
    log = "ERROR: Connection timeout"
    print(f"Processing data: {log}")
    if c.validate(log) == 1:
        result = c.process(log)
        if result is not None:
            print(c.format_output(result))
    else:
        print("IMPOSSIBLE VALIDATION FAILED")

    print("\n=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")
    num = [0]
    text = ["      l  b   ", "hq qoih"]
    log = "ERROR: Connection timeout"

    test = [num, text, log]
    li = [a, b, c]
    try:
        for data in test:
            for item in li:
                val = item.validate(data)
                if val == 1:
                    print(item.format_output(item.process(data)))
    except Exception as e:
        print({e})
