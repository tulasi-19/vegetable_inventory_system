function confirmDelete() {

    let result = confirm("Are you sure you want to delete this record?");

    return result;

}


function confirmEdit() {

    let result = confirm("Do you want to edit this record?");

    return result;

}
function validateVegetableForm() {

    let name = document.getElementById("vegetable-name").value;
    let quantity = document.getElementById("quantity").value;
    let purchase = document.getElementById("purchase-price").value;
    let selling = document.getElementById("selling-price").value;


    if(name == "") {
        alert("Please enter vegetable name");
        return false;
    }


    if(quantity <= 0) {
        alert("Quantity must be greater than 0");
        return false;
    }


    if(purchase < 0 || selling < 0) {
        alert("Price cannot be negative");
        return false;
    }


    return true;
}
function searchVegetable(){

    let input = document.getElementById("searchBox");

    let filter = input.value.toLowerCase();

    let table = document.querySelector("table");

    let rows = table.getElementsByTagName("tr");


    for(let i = 1; i < rows.length; i++){

        let name = rows[i].getElementsByTagName("td")[1];


        if(name){

            let text = name.textContent || name.innerText;


            if(text.toLowerCase().includes(filter)){

                rows[i].style.display = "";

            }
            else{

                rows[i].style.display = "none";

            }
        }
    }
}


const chart = document.getElementById("inventoryChart");

if (chart && window.PAGE_TOTALS) {

    new Chart(chart, {

        type: "bar",

        data: {

            labels: [
                "Vegetables",
                "Suppliers",
                "Purchases",
                "Sales"
            ],

            datasets: [{
                label: "Count",

                data: [
                    window.PAGE_TOTALS.totalVegetables,
                    window.PAGE_TOTALS.totalSuppliers,
                    window.PAGE_TOTALS.totalPurchases,
                    window.PAGE_TOTALS.totalSales
                ]
            }]
        }

    });

}