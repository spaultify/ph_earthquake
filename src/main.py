import httpx
import pandas as pd
import io


def query_builder(query: str, value: str):
    return f"?{query}={value}"


q = query_builder("test", "1")


def fetch_data():
    with httpx.Client(timeout=30.0) as http_client:
        # url = "https://earthquake.usgs.gov/fdsnws/event/1/application.json"
        # params = {"format": "geojson"}
        t_url = "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&minlatitude=4.414956&maxlatitude=21.121781&minlongitude=114.28185&maxlongitude=126.60507"
        response = http_client.get(t_url)
        buffer = io.StringIO(response.content.decode())

        df = pd.read_csv(buffer)
        df.sort_values(by=["time"], ascending=[False], inplace=True)

        df["radius"] = df["mag"] * 1.5

        print(df.head())

        return df
        # with open("data.csv", "w+") as f:
        #     f.write(response.content.decode())
        #     print("Data downloaded!")


def main():
    print("Hello from ph-earthquake!")
    fetch_data()


if __name__ == "__main__":
    main()
