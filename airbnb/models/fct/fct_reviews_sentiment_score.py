from textblob import TextBlob


def model(dbt, session):
    dbt.config(
        materialized="table",
        packages=["textblob", "snowflake-connector-python[pandas]"],
    )

    reviews_df = dbt.ref("fct_reviews").to_pandas()
    reviews_df["SENTIMENT_SCORE"] = reviews_df["REVIEW_TEXT"].apply(
        lambda review: TextBlob(review).sentiment.polarity
    )

    return reviews_df
