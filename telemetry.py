# Must install all the import packages first
import pandas as pd
from urllib.request import urlopen
import json

response = urlopen('https://api.openf1.org/v1/laps?session_key=9161&driver_number=63&lap_number=8')
data = json.loads(response.read().decode('utf-8'))

df = pd.DataFrame(data)
print(df.T)

#print(data)

# ------ If using fastf1 package: ------

# I've already downloaded this to my laptop
# import fastf1 

# If I want to cache the fastf1 files to be available
# on my local machine without re-downloading every time:

#CACHE_DIR = "[ADD THE FILEPATH]" 
# fastf1.Cache.enable_cache(CACHE_DIR)

# Importing session times:
#session = fastf1.get_session(2025, 'Singapore', 'Race')
#session.load()