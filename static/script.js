const sidebar = document.querySelector(".sidebar");
const sidebarToggle = document.querySelector("#sidebar-toggle");

if (sidebar && sidebarToggle) {
    
    console.log("Sidebar ditemukan!");
    console.log("Tombol ditemukan!");

    sidebarToggle.addEventListener("click", function() {

        console.log("TOMBOL DIKLIK BOLO!");
        
        sidebar.classList.toggle("hidden");
    
        console.log(sidebar.classList);

    });
}