import geopandas as gpd
import matplotlib.pyplot as plt

def main() -> None:
    whimple = (303000, 95700, 306000, 98700)
    roads = gpd.read_file("data/oproad_gb.gpkg", layer="road_link", bbox=whimple)
    print(len(roads))
    roads.plot()
    plt.show()
    
    
    