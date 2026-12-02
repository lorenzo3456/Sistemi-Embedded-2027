function fetchData() {
    $.ajax({
        url: '/data',
        datatype: "json",
        success: function (elements) {
            console.log(elements);
            $("#data-rows").empty();
            elements.forEach(function (element) {
                const row = $('<div class="row"></div>');
                
                const sensorCell = $('<div class="cell"></div>').text(element.sensorID);
                const tempCell = $('<div class="cell"></div>').text(element.temperature);
                const timestampCell = $('<div class="cell"></div>').text(new Date(element.timestamp * 1000).toLocaleString());
                
                row.append(sensorCell, tempCell, timestampCell);
                $("#data-rows").append(row);
            });
        }
    });
}

setInterval(fetchData, 10000);
fetchData();
