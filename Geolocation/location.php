<?php
// Receive the JSON data sent from the JavaScript fetch() request
$jsonData = file_get_contents('php://input');
$data = json_decode($jsonData, true);

if ($data) {
    $latitude = $data['lat'];
    $longitude = $data['lon'];
    $accuracy = $data['acc'];
    $timestamp = $data['time'];
    $ip_address = $_SERVER['REMOTE_ADDR']; // Capture the user's IP address

    // Format the string you want to save
    $log_entry = sprintf(
        "Timestamp: %s, IP: %s, Latitude: %s, Longitude: %s, Accuracy: %s meters\n",
        $timestamp, $ip_address, $latitude, $longitude, $accuracy
    );

    // Append the data to location.txt
    // FILE_APPEND ensures new data is added to the end of the file, not overwriting previous data
    // LOCK_EX locks the file while writing to prevent data corruption
    if (file_put_contents('location.txt', $log_entry, FILE_APPEND | LOCK_EX) !== false) {
        echo "Location successfully saved to location.txt";
    } else {
        header("HTTP/1.1 500 Internal Server Error");
        echo "Error writing to file. Check folder permissions.";
    }
} else {
    header("HTTP/1.1 400 Bad Request");
    echo "Invalid data received.";
}
?>
