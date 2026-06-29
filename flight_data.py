class FlightData:
    def __init__(self, price, origin_airport, destination_airport, out_date, return_date):
        """
        Initializes new flight data with specific travel details

        Parameters:
        :param price: The cost of the flight
        :param origin_airport: The IATA code of the origin airport
        :param destination_airport: The IATA code of the destination airport
        :param out_date: Departure date
        :param return_date: Return date
        """

        self.price = price
        self.origin_airport = origin_airport
        self.destination_airport = destination_airport
        self.out_date = out_date
        self.return_date = return_date

def find_cheapest_flight(data):
    """
    Parses flight data returned from Amadeus API to find cheep flights

    Args:
        data (dict): JSON data containing flight information returned from the API
    Returns:
        FlightData: An instance of the FlightData class containing information about the cheep flight,
        or NA if no cheep flights are found.
    """

    # Handle empty data if no flights are found
    if data is None or not data['data']:
        print("No flight data")
        return FlightData("N/A", "N/A", "N/A", "N/A", "N/A")
    # Data from the first flight in JSON
    first_flight = data['data'][0]
    lowest_price = float(first_flight['price']['grandTotal'])
    origin = first_flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
    destination = first_flight["itineraries"][0]["segments"][0]["arrival"]["iataCode"]
    out_date = first_flight["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]
    return_date = first_flight["itineraries"][1]["segments"][0]["departure"]["at"].split("T")[0]

    # Initialize FlightData with info from the First Flight
    cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date)

    for flight in data['data']:
        price = float(flight['price']['grandTotal'])
        if price < lowest_price:
            lowest_price = price
            origin = flight["itineraries"][0]["segments"][0]["departure"]["iataCode"]
            destination = flight["itineraries"][0]["segments"][0]["arrival"]["iataCode"]
            out_date = flight["itineraries"][0]["segments"][0]["departure"]["at"].split("T")[0]
            return_date = flight["itineraries"][1]["segments"][0]["departure"]["at"].split("T")[0]
            cheapest_flight = FlightData(lowest_price, origin, destination, out_date, return_date)
            print(f"Lowest price to {destination} is ${lowest_price}")
    return cheapest_flight