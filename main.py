from workflow.graph import build_graph

app=build_graph()

#Assume url format:  https://www.youtube.com/watch?v=VIDEO_ID
url_1 = "https://www.youtube.com/watch?v=RGaW82k4dK4"
url_2 = "https://www.youtube.com/watch?v=dauh0KOVMgE"
url="https://www.youtube.com/watch?v=9PpNmDgUDH8"
response = app.invoke({"youtube_url":url})
print(response)