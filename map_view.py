import tkinter as tk
from tkintermapview import TkinterMapView

def view_route(route):

    # Create window
    window = tk.Tk()

    # Create map
    map_widget = TkinterMapView(window, width=800, height=800)

    # Display map
    map_widget.pack(fill="both", expand=True)

    # Change the map source to Google Maps
    map_widget.set_tile_server("https://mt0.google.com/vt/lyrs=m&x={x}&y={y}&z={z}", max_zoom=22)

    # Center map on East bank campus
    map_widget.set_position(44.974830, -93.235353)

    # Set zoom level
    map_widget.set_zoom(18)

    # Draw the shortest path in maroon
    map_widget.set_path(route, color="maroon")


    # Add starting and ending markers
    map_widget.set_marker(route[0][0], route[0][1], text="Start")
    map_widget.set_marker(route[-1][0], route[-1][1], text="Destination")


    # Window settings
    window.geometry("1000x800")
    window.title("Shortest path")
    window.resizable(False, False)
    window.mainloop()
