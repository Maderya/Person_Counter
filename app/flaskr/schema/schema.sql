-- DetectionLog table --
CREATE TABLE IF NOT EXISTS DetectionLog (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    class_name TEXT NOT NULL,
    detected_time TEXT NOT NULL
);

-- ObjectCounts --
CREATE TABLE IF NOT EXISTS ObjectCounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    counter_inside INTEGER NOT NULL,
    counter_outside INTEGER NOT NULL,
    counter_detected_person INTEGER NOT NULL,
    time_uploaded TEXT NOT NULL
);