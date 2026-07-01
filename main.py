# We will import the modules and libraries
import json,unittest,datetime

# read the Json's files with open function

with open("./data-1.json","r",encoding="utf-8") as f:
    jsondata1 = json.load(f)

with open("./data-2.json","r",encoding="utf-8") as f:
    jsondata2 = json.load(f)

with open("./data-result.json","r",encoding = "utf-8") as f:
    jsonExpectedResult = json.load(f)


def convertFromFormat1(jsonObject):

# datajson1, New dictionary will created for same format as expected result.
   sublocations = jsonObject["location"].split("/")

   result = {
    "deviceID": jsonObject["deviceID"],
    "deviceType": jsonObject["deviceType"],
    "timestamp": jsonObject["timestamp"],
    "location": {
        "country": sublocations[0],
        "city": sublocations[1],
        "area": sublocations[2],
        "factory": sublocations[3],
        "section": sublocations[4]
    },
    "data": {
        "status": jsonObject['operationStatus'],
        "temperature": jsonObject['temp']
}
   }
   return result

# data-json2, New dictionary will created for same format as expected result.

def convertFromFormat2(jsonObject):
    data = datetime.datetime.strptime(jsonObject['timestamp'], "%Y-%m-%dT%H:%M:%S.%fZ")
    timestamp = round((data-datetime.datetime(1970,1,1)).total_seconds()*1000) # this is the Unix Epoch method/approach. this means computer or python fixed that 0 day and 00:00:00 time starts from 1 january 1970. it convert datetime into milliseconds

    result = {
    "deviceID": jsonObject['device']['id'],
    "deviceType": jsonObject['device']['type'],
    "timestamp": timestamp,
    "location": {
        "country":jsonObject["country"],
        "city": jsonObject["city"],
        "area": jsonObject["area"],
        "factory": jsonObject["factory"],
        "section": jsonObject["section"]
    },
    "data" : jsonObject["data"],
    }
    return result


def main(jsonObject):
    result = {}
    if jsonObject.get('device') == None:
        result = convertFromFormat1(jsonObject)
    else:
        result = convertFromFormat2(jsonObject)
    return result
    
    # Test cases using unittest module
class TestSolution(unittest.TestCase):

    # Sanity test to ensure the expected result is as intended
    # converts json data to python objects usnig json.loads and json.dumps
    def test_sanity(self):

        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(
            result,
            jsonExpectedResult
        )

    def test_dataType1(self):

        result = main (jsondata1)
        self.assertEqual(
            result,
            jsonExpectedResult,
            'Converting from Type 1 failed'
        )

    def test_dataType2(self):

        result = main (jsondata2)
        self.assertEqual(
            result,
            jsonExpectedResult,
            'Converting from Type 2 failed'
        )

if __name__ == '__main__':
    # run the tests
    unittest.main()
