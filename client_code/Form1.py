from ._anvil_designer import Form1Template
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.users

class Form1(Form1Template):

  def __init__(self, **properties):
    # You must call self.init_components() before doing anything else in this function
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    self.me_marker = None
    
  def geolocator_1_update_location (self, lat, lng, **event_args):
    # This method is called when the user's location is updated
    if not self.me_marker:
      self.me_marker = GoogleMap.Marker(position=GoogleMap.LatLng(lat,lng))
      self.map_1.add_component(self.me_marker)
    else:
      self.me_marker.position = GoogleMap.LatLng(lat,lng)
    
    self.map_1.center = self.me_marker.position
    self.map_1.zoom = 8
    

    
