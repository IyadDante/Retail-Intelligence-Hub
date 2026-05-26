from fastapi import FastAPI

app = FastAPI(
    title="ProductTrendAPI",
    description="A simulated API for tracking Canadian regional product trends.",
    version="1.0.0"
)

TREND_DATA = [

    # Laptop strongly trending in Ontario
    {
        "ProductID": 1,
        "Province": "Ontario",
        "WeeklySearchIncrease": 28,
        "ClickThroughRate": 14.2,
        "CustomerInterestScore": 96
    },

    # Headphones exploding in BC
    {
        "ProductID": 3,
        "Province": "British Columbia",
        "WeeklySearchIncrease": 35,
        "ClickThroughRate": 18.5,
        "CustomerInterestScore": 98
    },

    # Jackets trending in Alberta
    {
        "ProductID": 7,
        "Province": "Alberta",
        "WeeklySearchIncrease": 30,
        "ClickThroughRate": 16.1,
        "CustomerInterestScore": 95
    },

    # Novels popular in Quebec
    {
        "ProductID": 12,
        "Province": "Quebec",
        "WeeklySearchIncrease": 32,
        "ClickThroughRate": 17.3,
        "CustomerInterestScore": 97
    },

    # Board Games rising in Ontario
    {
        "ProductID": 13,
        "Province": "Ontario",
        "WeeklySearchIncrease": 26,
        "ClickThroughRate": 13.8,
        "CustomerInterestScore": 92
    },

    # Tennis rackets becoming popular in BC
    {
        "ProductID": 11,
        "Province": "British Columbia",
        "WeeklySearchIncrease": 24,
        "ClickThroughRate": 12.6,
        "CustomerInterestScore": 90
    }
]

@app.get("/trends")
def get_product_trends():
    """
    Returns a list of trending products across different Canadian provinces.
    """
    return TREND_DATA