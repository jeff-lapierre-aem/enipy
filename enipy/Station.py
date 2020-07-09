###
# Python 2/3 compatibility stuff
from __future__ import absolute_import
from __future__ import print_function
from __future__ import division
from __future__ import unicode_literals
from io import IOBase, open   #needed for python 3 file instance checking
#needed for string instance checking
try: basestring
except NameError: 
    basestring = (str, bytes)
    
class Station ( ):
    '''
    Class that holds information about a single sensor,
    Included in here are some numbers to help with determining the 'quality' of the 
    sensor (threshold and signal).  These are used to determine which sensors to 
    look at for each cell.

    Parameters
    ----------
    lat : int
        latitiude
    lon : int
        longitude
    alt : int
        altitude,
    gpsVisibility : boolean
        Value for settings the value for stations tracking satellites

    Returns
    -------
    None
        This class has only a single constructor object
    '''
    def __init__( self, ID, lat, lon, alt=0, gpsVisibility=True):
        self.ID  = ID
        self.lat = lat
        self.lon = lon
        self.alt = alt
        self.gpsVisibility = gpsVisibility
        self.pt  = lat,lon,alt #this is convenient for passing the location to a distance function

