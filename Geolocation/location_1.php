<?php
// 1. Receive the JSON data sent by the JavaScript
$json = file_get_contents('php://input');
$data = json_decode($json, true);

// 2. Check if we received valid coordinates
if (isset($data['lat']) && isset($data['lon'])) {
    // 3. Format the data: "Latitude,Longitude"
    // We add a newline "\n" so multiple entries are on separate lines
    $line = $data['lat'] . "," . $data['lon'] . "\n";

    // 4. Save to 'location.txt' (FILE_APPEND keeps old data instead of overwriting)
    file_put_contents('location.txt', $line, FILE_APPEND);
    
    echo "Location saved successfully";
} else {
    echo "No valid data received";
}
?>
