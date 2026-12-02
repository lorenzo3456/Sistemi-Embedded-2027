# import json
# from database import db
# jsonString = {
#             'temperatures' : [
#                 {
#                     'sensorID' : 1,
#                     'temperature' : 24,
#                     'timestamp' : 12558949
#                 },
#                 {
#                     'sensorID' : 2,
#                     'temperature' : 23,
#                     'timestamp' : 12558949
#                 },
#                 {
#                     'sensorID' : 3,
#                     'temperature' : 24,
#                     'timestamp' : 12558949
#                 } 
#             ]
#         }

# print(jsonString.get('temperatures'))

# tupleArray = []

# for element in jsonString.get('temperatures'):
#     tupleArray.append((element['sensorID'],element['temperature'],element['timestamp']))

# print(tupleArray)

# db(user='pythonUser', pwd='pythonPWD', url=MQTT_BROKER_HOST, db='tuoDB').insert(
#     table = 'Temperatures',
#     columns = ['sensorID', 'temperature', 'timestamp'],
#     elements = tupleArray,
# )