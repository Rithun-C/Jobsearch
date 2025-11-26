import requests
import json
import os
from dotenv import load_dotenv
load_dotenv('job-saas/.env')
import requests
from pprint import pprint

# Structure payload.

data = json.dumps({
    "input": [{"location":"paris","keyword":"product manager","country":"FR","time_range":"Past month","job_type":"Full-time","experience_level":"Internship","remote":"On-site","company":"","location_radius":""}],
})

payload = {
    'source': 'universal',
    'url': "https://www.linkedin.com/feed/",
}

# Get response.
response = requests.request(
    'POST',
    'https://realtime.oxylabs.io/v1/queries',
# Your credentials go here
    auth=('Rithun_sVTEf', 'Rithun_101104'),
    json=payload,
)

pprint(response.json())