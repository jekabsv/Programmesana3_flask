from flask import Flask, request, jsonify
import mysql.connector
import json

#comment ahh

app = Flask(__name__)

sql = "INSERT INTO _data (__data) VALUES (%s)"
sql2 = "INSERT INTO _data (temperature, humidity, light) VALUES (%s, %s, %s, %s)"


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
    mycursor.execute(sql2, (temperature, humidity, light))
    mydb.commit()
    
    mycursor.close()
    mydb.close()
    
    print(data)
    app.logger.info(f"Received sensor data: {data}")


    return jsonify({
        "status": "success",
        "received": data
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
