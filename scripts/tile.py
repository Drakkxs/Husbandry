class _Tile():
    def __init__(self, tileLevel, x, z):
        self.tileData = _TileData(self)
        self.tileLevel = tileLevel;
        self.x = x;
        self.z = z;

    def getTileLevel(self):
        return self.tileLevel;

    def getTileData(self):
        return self.tileData;

    def __str__(self):
        return format({
            "data": format(self.tileData),
            "x": self.x,
            "z": self.z
        });

class _TileData():

    def __init__(self, tile):
        self.tile = tile;
        self.data = {};

    def get(self, dataType):
        if (dataType not in self.data.keys()): return;
        return self.data[dataType];

    def set(self, dataType, data):
        self.data[dataType] = data;
        return self.data;

    def __str__(self):
        return format(self.data);

class _TileLevel(): 

    def __init__(self, name, max_x, max_z):
        self.name = name;
        self.max_x = max_x;
        self.max_z = max_z;
        self.tiles = [[_Tile(self, x, z) for x in range(self.max_x)] for z in range(self.max_z)];

    def getTile(self, x, z):
        return self.tiles[x][z];

    def __str__(self):
        return format({
            "name": self.name,
            "max_x": self.max_x,
            "max_z": self.max_z
        });


# tileLevel = _TileLevel("test", 6, 6)
# tile = tileLevel.getTile(0, 0);
# tileData = tile.getTileData()
# tileType = tileData.get("type")
# print(tileLevel)