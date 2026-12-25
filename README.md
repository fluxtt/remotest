# Remotest

Draw a box or a shape on a map, and find the point inside it that is furthest from any road.

## Commands

```
uv sync            # install everything
uv run pytest      # run the tests
uv run remotest    # run the program
```

Put map data in `data/`. Git ignores it. Put tests in `tests/`, for example `tests/test_distance.py`.

## Rules that apply to every step

- **Calculate in metres.** Use British National Grid (EPSG:27700). Use longitude and latitude (EPSG:4326) only for the web map.
- **Roads outside the region count.** The nearest road can be just past the edge of your box.
- **Test with invented roads first.** You can work out the correct answer on paper.

## Steps

### 0. Set up

- [x] Folder, Git and uv
- [x] Run `uv sync` on your PC

**Test**

- [x] `uv run remotest` prints a message

### 1. Load the roads

- [x] Download [OS Open Roads](https://www.ordnancesurvey.co.uk/products/os-open-roads) as a GeoPackage and put it in `data/`
- [x] Write a function that loads only the roads inside a given box. Look at the `bbox` and `layer` arguments of `geopandas.read_file`. The layer is `road_link`
- [x] Plot the roads near your village

**Tests**

- [ ] The coordinate system is EPSG:27700
- [ ] The length of each road shape is close to its `length` value in the data
- [ ] The plot looks like the real map

### 2. Measure one point

- [ ] Write a function that takes a point and gives the distance to the nearest road
- [ ] Use a spatial index, so that it does not check every road. Look at `shapely.STRtree.query_nearest`

**Tests**

- [ ] One straight road along x = 0: the point (300, 50) gives 300
- [ ] A point on a road gives 0
- [ ] For 100 random points, the index gives the same answers as a slow check of every road

### 3. Find the most remote point in a box

- [ ] Make a grid of points in the box, measure them all and keep the furthest
- [ ] Load the roads in the box plus a margin around it
- [ ] If the answer is larger than the margin, make the margin larger and try again. A road that you did not load could be nearer

**Tests**

- [ ] Roads on all four sides of a 1000 m square: the answer is (500, 500), at 500 m
- [ ] Roads on all four sides of a 4000 m by 2000 m box: the distance is 1000 m
- [ ] Box from x = 0 to x = 1000, with long roads at x = -5000 and x = 1100: the answer is on the edge x = 0, at 1100 m. This fails if you forget the roads outside

### 4. Make the answer exact

A grid can miss the best point. With 100 m spacing, the true distance can be up to 71 m more than your answer.

- [ ] Split the box into square cells and measure the centre of each one
- [ ] Work out the best possible distance in a cell: the centre distance plus half the diagonal
- [ ] Throw away cells that cannot beat the best point so far. Split the others into four, and repeat
- [ ] Stop when no cell can improve the answer by more than 1 m

**Tests**

- [ ] It passes all the tests from step 3, to within 1 m
- [ ] It is never more than 1 m worse than a fine grid, on 20 sets of random roads
- [ ] It measures far fewer points than a 1 m grid

### 5. Accept any shape

- [ ] Accept a polygon as well as a box
- [ ] Remove the sea. [OS Boundary-Line](https://www.ordnancesurvey.co.uk/products/boundary-line) has free boundaries
- [ ] Run it for all of Devon

**Tests**

- [ ] For an L-shaped region, the answer is inside the L
- [ ] For a region that is half sea, the answer is on land
- [ ] A region with no land gives a clear message, not a crash
- [ ] Dartmoor: compare your answer with the [published result](https://dartefacts.co.uk/dartefact/the-remotest-point-on-dartmoor/). It gives 4.1 miles (about 6.6 km) without the Army roads, and 3.9 miles (about 6.3 km) with the public part of them. Both points are near Black Ridge. If yours is different, find out which road causes it

### 6. Draw on a map

- [ ] Make a small web server with one address that takes a shape and gives back the point and the distance. FastAPI is a good choice
- [ ] Make a page with [Leaflet](https://leafletjs.com) and [Leaflet-Geoman](https://github.com/geoman-io/leaflet-geoman), with rectangle and polygon buttons
- [ ] When you finish a shape (the `pm:create` event), send it to the server as GeoJSON
- [ ] Convert the shape to EPSG:27700, and convert the answer back
- [ ] Show the point, the distance, and a line to the nearest road
- [ ] Credit OpenStreetMap and Ordnance Survey on the map

**Tests**

- [ ] A point converted to EPSG:4326 and back moves less than 1 m
- [ ] A small box around your village gives an answer that looks right
- [ ] The same Dartmoor box gives the same answer in the web page and in Python
- [ ] A very large box shows a message or a progress sign, and does not freeze the page

### 7. Choose what counts as a road

- [ ] Add OpenStreetMap data for Devon from [Geofabrik](https://download.geofabrik.de/europe/united-kingdom/england/devon.html)
- [ ] Add options to the page: public roads only, private roads, tracks
- [ ] Show how the answer moves when you change the option

**Tests**

- [ ] When you add more types of road, the distance never gets larger
- [ ] With "public roads only", the answer is close to the one from step 5

### 8. Make it fast

- [ ] Measure first: points per second, and which part is slow
- [ ] Use all the CPU cores. Split the map into tiles, and give each tile a margin
- [ ] Make a remoteness map of Devon, with a colour for each distance
- [ ] Do all of Great Britain with 10 m cells. This is more than 2 billion cells, so you cannot hold it all in memory in the simple way

**Tests**

- [ ] One core and all cores give the same map
- [ ] There are no visible lines where the tiles meet
- [ ] The highest point on the Devon map agrees with step 5, to within one cell

## Ideas for later

- Furthest from a house, a pub or a phone mast
- Walking time with hills and rivers, not straight-line distance
- A circular walk that stays as far from roads as possible, found with a genetic algorithm
