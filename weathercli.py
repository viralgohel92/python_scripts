import argparse
weather_data={
    "ahemdabad":{'tem':50,'condition':"sunny"},
    "rajkot":{'tem':30,'condition':"cloudy"},
    "morbi":{'tem':40,'condition':"sunny"},
    "porbandar":{'tem':20,'condition':"rainy"},
}

parser = argparse.ArgumentParser(description="weather cli")
parser.add_argument("name")
arg = parser.parse_args()

def weather_cli():
    name = arg.name
    if name in weather_data:
        data = weather_data[name]
        print(f'''
        {name.title()}
        temprature :{data['tem']}
        condition :{data['condition']}
        ''')

weather_cli()