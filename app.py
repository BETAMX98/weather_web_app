from flask import Flask, request, render_template
import requests


def weather_api(x):
    url = "https://api.weatherstack.com/current?access_key=f6fb4e9ce5850d8ee3d9a5e43defae48"
    querystring = {"query":x}
    response = requests.get(url, params=querystring)
    response = response.json()
    return response
#response = weather_api()


app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/search', methods=['POST'])
def search():
    user_input = request.form['query'].strip()
    response = weather_api(user_input)
    country = response['location']['country']
    city = response['location']['region']
    temp = response['current']['temperature']
    sunrise = response['current']['astro']['sunrise']
    sunset = response['current']['astro']['sunset']
    moonrise = response['current']['astro']['moonrise']
    moonset = response['current']['astro']['moonset']
    moon_phase = response['current']['astro']['moon_phase']
    moon_illumination = response['current']['astro']['moon_illumination']
    co = response['current']['air_quality']['co']
    no2 = response['current']['air_quality']['no2']
    o3 = response['current']['air_quality']['o3']
    so2 = response['current']['air_quality']['so2']
    pm2_5 = response['current']['air_quality']['pm2_5']
    pm10 = response['current']['air_quality']['pm10']
    usepaindex = response['current']['air_quality']['us-epa-index']
    gpdefraindex = response['current']['air_quality']['gb-defra-index']
    wind_speed = response['current']['wind_speed']
    wind_degree = response['current']['wind_degree']
    wind_dir = response['current']['wind_dir']
    pressure = response['current']['pressure']
    precip = response['current']['precip']
    humidity = response['current']['humidity']
    cloudcover = response['current']['cloudcover']
    feelslike = response['current']['feelslike']
    uv_index = response['current']['uv_index']
    visibility = response['current']['visibility']
    is_day = response['current']['is_day']
    symbol = ""
    if is_day == "yes":
        symbol = '☀️'
    else:
        symbol = '🌙'

    return render_template('result.html',l18 = country, l19 = city,
                           l20 = temp, l21 = sunrise, l22 = sunset,
                           l23 = moonrise, l24 = moonset, l25 = moon_phase,
                           l26 = moon_illumination, l27 = co, l28 = no2,
                           l29 = o3, l30 = so2, l31 = pm2_5, l32 = pm10, 
                           l33 =  usepaindex, l34 = gpdefraindex, 
                           l35 = wind_speed, l36 = wind_degree,
                           l37 = wind_dir, l38 = pressure,
                           l39 = precip, l40 = humidity, l41 = cloudcover, 
                           l42 = feelslike, l43 = uv_index,
                           l44 = visibility, l45 = is_day,
                           l46 = symbol
                           )
    
    
    


if __name__ == '__main__':
    app.run(debug=True)