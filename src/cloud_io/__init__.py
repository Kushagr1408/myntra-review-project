import pandas as pd


class MongoIO:

    def __init__(self):
        pass

    def store_reviews(
        self,
        product_name: str,
        reviews: pd.DataFrame
    ):

        print("MongoDB storage skipped")

    def get_reviews(
        self,
        product_name: str
    ):

        return None