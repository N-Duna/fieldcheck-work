"""Return named fields without mixing the calculation with printing."""


def describe_run(name, minutes):
    return {
        "name": name,
        "hours": minutes / 60,
    }


if __name__ == "__main__":
    record = describe_run("thermal", 90)
    print(record)
    print(record["hours"])
