
from project import load_transactions_from_csvFile


def test_load_transactions_from_csvFile():

    transactions = load_transactions_from_csvFile("data","transactions.csv")

    assert len(transactions) == 6
    assert transactions[0]["amount"] == 42.50
    assert isinstance(transactions[0]["amount"], float)
    assert transactions[3]["country"] == "NG"
