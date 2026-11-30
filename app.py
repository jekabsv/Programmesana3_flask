from flask import Flask, request, jsonify
import mysql.connector
import json


app = Flask(__name__)

sql_depricated = "INSERT INTO _data (__data) VALUES (%s)"

#http://localhost:5000/filter/data?date_from=2026-11-16+12:00:00&date_to=2026-11-16+12:55:00
#http://localhost:5000/filter/data?date_from=2026-11-06+11:22:00&date_to=2026-11-10+11:22:00

@app.route('/sensor/data', methods=['POST'])
def receive_sensor_data():
    mydb = mysql.connector.connect (
        host="database",
        user="root",
        password="root",
        database="jacobsDB",
        port=3306
    )
    mycursor = mydb.cursor()

    data = request.get_json()

    temperature = data.get('temperature')
    humidity = data.get('humidity')
    light = data.get('light')


    json_string = json.dumps(data)
    
    # mycursor.execute(sql, (json_string,))
    sql = "INSERT INTO _data (temperature, humidity, light) VALUES (%s, %s, %s)"
    mycursor.execute(sql, (temperature, humidity, light))
    mydb.commit()
    
    mycursor.close()
    mydb.close()
    
    print(data)
    app.logger.info(f"Received sensor data: {data}")


    return jsonify({
        "status": "success",
        "received": data
    }), 200

@app.route('/filter/get', methods=['GET'])
def Give_data():
    mydb = mysql.connector.connect (
            host="database",
            user="root",
            password="root",
            database="jacobsDB",
            port=3306
        )
    mycursor = mydb.cursor()
    date_from = request.args["date_from"]
    date_to = request.args["date_to"]

    sql = "SELECT * FROM _data WHERE created_at between %s and %s"
    mycursor.execute(sql, (date_from, date_to))

    mydb.commit()
    mydb.close()

    return jsonify({
        "status": "success";
    }), 200


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)


