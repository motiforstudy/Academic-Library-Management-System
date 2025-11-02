from library import Library


class SystemAdmin:

    total_transactions = 0

    @classmethod
    def update_transactions_count(cls, amount : int = 1) -> None:
        cls.total_transactions += 1

    @classmethod
    def report_stats(cls) -> None:
        print (f"total_actions: {cls.total_transactions}, max borrow days {Library.max_borrow_days}")