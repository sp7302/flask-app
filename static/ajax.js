function getInfo(name) {
    if (name === "") {
        document.getElementById("infodiv").innerHTML = "Information goes here";
        return;
    }

    const ajax = new XMLHttpRequest();

    ajax.onreadystatechange = function () {
        if (ajax.readyState === 4 && ajax.status === 200) {
            document.getElementById("infodiv").innerHTML = ajax.responseText;
        }
    };

    ajax.open("GET", "/info?name=" + encodeURIComponent(name), true);
    ajax.send();
}