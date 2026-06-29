import os
import requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

IATA_ENDPOINT = "https://test.api.amadeus.com/v1/reference-data/locations"
FLIGHT_ENDPOINT = "https://test.api.amadeus.com/v2/shopping/flight-offers"
TOKEN_ENDPOINT = "https://test.api.amadeus.com/v1/security/oauth2/token"

class FlightSearch:

    def __init__(self):
        """
        Retrieves the API key and secret from the environment variables 'AMADEUS_API_KEY' and 'AMADEUS_API_SECRET'.
        Instance variables:
        _api_key: str: The API key for authentication with Amadeus, sourced from the .env file
        _api_secret: str: The API secret for authentication with Amadeus, sourced from the .env file
        _token (str): The authentication token obtained by calling the _get_new_token method.
        """
        self._api_key = os.environ.get("AMADEUS_API_KEY")
        self._api_secret = os.environ.get("AMADEUS_SECRET")
        self._token = self._get_new_token()

    def _get_new_token(self):
        """
        Generates the authentication token used for accessing the Amadeus API and returns it.
        This function makes a POST request to the Amadeus token endpoint with the required authentication (API key and secret).
        Upon receiving a response, updates the FlightSearch instance's token.

        Returns:
            str: The new access token obtained from the Amadeus API response.
        """

        header = {
            "Content-Type": "application/x-www-form-urlencoded"
        }
        body = {
            "grant_type": "client_credentials",
            "client_id": self._api_key,
            "client_secret": self._api_secret
        }
        response = requests.post(TOKEN_ENDPOINT, headers=header, data=body)

        print(f"Your token is: {response.json()['access_token']}")
        print(f"Your token expires in: {response.json()['expires_in']} seconds")
        return response.json()['access_token']

    def get_destination_code(self, city_name):
        """
        Returns:
            str: The IATA code for the given city name. N/A if no match is found due to an IndexError, or "Not Found" if no match i found due to a KeyError.
        """
        print(f"Using this token to get destination: {city_name}")
        headers = {
            "Authorization": f"Bearer {self._token}"
        }
        params = {
            "keyword": city_name,
            "subType": "CITY,AIRPORT"
        }
        response = requests.get(IATA_ENDPOINT, headers=headers, params=params)
        #print(f"Status code: {response.status_code}. Response: {response.text}")
        if response.status_code != 200:
            print(f"API Error for {city_name}: {response.status_code}")
            return 'API Error'
        try:
            code = response.json()['data'][0]['iataCode']
        except IndexError:
            print(f"IndexError: No airport code found for {city_name}")
            return 'N/A'
        except KeyError:
            print(f"KeyError: No airport code found for {city_name}")
            return 'Not Found'
        return code

    def check_flights(self, origin_city_code, destination_city_code, from_time, to_time):
        """
        Search for flight options between two cities on the specified date range.
        Parameters:
            :param origin_city_code: (str) The IATA code for the departure city.
            :param destination_city_code: (str) The IATA code for the destination city.
            :param from_time: (datetime) The departure date.
            :param to_time: (datetime) The return date.
        Returns:
            :return: dict or None: A dictionary containing flight information, or None if no flights are found.
        """

        headers = {
            "Authorization": f"Bearer {self._token}"
        }
        params = {
            "originLocationCode": origin_city_code,
            "destinationLocationCode": destination_city_code,
            "departureDate": from_time.strftime("%Y-%m-%d"),
            "returnDate": to_time.strftime("%Y-%m-%d"),
            "adults": "1",
            "nonStop": "true",
            "currencyCode": "USD",
            "max": "10"
        }
        response = requests.get(
            FLIGHT_ENDPOINT,
            headers=headers,
            params=params
        )

        if response.status_code != 200:
            print(f"check_flight() response code: {response.status_code}")
            print("There was a problem with the flight search.\n"
                  "For details on status codes, check the API documentation:\n"
                  "https://developers.amadeus.com/self-service/category/flights/api-doc/flight-offers-search/api-reference")
            print(f"Response body: {response.text}")
            return None

        return response.json()

