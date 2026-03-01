import gmplot
import folium
import webbrowser
import os
#from geopy.geocoders import Nominatim
from geopy.geocoders import Photon

def displayWithGmplot(latitude, longitude):
    # Create a GoogleMapPlotter object centered around the specified coordinates
    gmap = gmplot.GoogleMapPlotter(latitude, longitude, 13)

    # Highlight the point with a marker
    gmap.marker(latitude, longitude, title="Highlighted Point")

    # Save the map to an HTML file
    gmap.draw("map_with_point_gmplot.html")

def displayWithFolium(latitude, longitude):
    # Create a map centered around the specified coordinates
    map = folium.Map(location=[latitude, longitude], zoom_start=13)

    # Add a marker to the map at the specified coordinates
    folium.Marker([latitude, longitude], popup="Highlighted Point").add_to(map)

    # Save the map to an HTML file
    map_file = "map_with_point.html"
    map.save(map_file)

    # Open the map in the default web browser
    webbrowser.open('file://' + os.path.realpath(map_file))

def displayLineWithFolium(point1, point2):
    # Create a map centered around the midpoint of the two points
    midpoint = [(point1['latitude'] + point2['latitude']) / 2, (point1['longitude'] + point2['longitude']) / 2]
    map = folium.Map(location=midpoint, zoom_start=6)

    # Add markers to the map at the specified coordinates
    folium.Marker([point1['latitude'], point1['longitude']], popup="Point 1: San Francisco").add_to(map)
    folium.Marker([point2['latitude'], point2['longitude']], popup="Point 2: Los Angeles").add_to(map)

    # Add a line connecting the two points
    folium.PolyLine(locations=[[point1['latitude'], point1['longitude']], [point2['latitude'], point2['longitude']]],
                    color='blue').add_to(map)

    # Save the map to an HTML file
    map.save("map_with_two_points.html")

    # Open the map in the default web browser
    webbrowser.open('file://' + os.path.realpath("map_with_two_points.html"))

# Create a geolocator object
#geolocator = Nominatim(user_agent="geoapiExercises")
geolocator = Photon(user_agent="measurements")

# Define the place name
placeName1 = "Bratislava, Slovakia"
placeName2 = "Prague, Czech republic"

# Get the location based on the place name
location1 = geolocator.geocode(placeName1)
location2 = geolocator.geocode(placeName2)

# Print the GPS coordinates
if not location1:
    print(f"Place '{placeName1}' not found.")
if not location2:
    print(f"Place '{placeName2}' not found.")

# Define the GPS coordinates for the two points
point1 = {'latitude': location1.latitude, 'longitude': location1.longitude}
point2 = {'latitude': location2.latitude, 'longitude': location2.longitude}

displayLineWithFolium(point1, point2)
