from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)


try:
    conn = mysql.connector.connect(
    host="yaboichinkychong.mysql.pythonanywhere-services.com",
    user="yaboichinkychong",
    password="mydatabase",
    database="yaboichinkychong$inventory_hs"
    )

    message = f'Connection to data Confirmed'
    mycursor = conn.cursor()


except mysql.connector.Error as e:
    results = ['Broken']
    message = 'Connection unavailable!!'


def add_product(productID, name, price, category, description):
    query = "INSERT INTO PRODUCT (productID, name, price, category, description) VALUES (%s, %s, %s, %s, %s);"
    values = (productID, name, price, category, description)
    mycursor.execute(query, values)
    conn.commit()

def add_restock(stockID, productID, restockDate, quantityAdded):
    query = "INSERT INTO STOCK (stockID, productID, restockDate, quantityAdded) VALUES (%s, %s, %s, %s);"
    values = (stockID, productID, restockDate, quantityAdded)
    mycursor.execute(query, values)
    conn.commit()



@app.route('/', methods = ['GET', 'POST'])
def index():
    if request.method == 'POST':
        productID = request.form['productID']
        name = request.form['name']
        price = request.form['price']
        category = request.form['category']
        description = request.form['description']
        add_product(productID, name, price, category, description)
    mycursor.execute("SELECT * FROM PRODUCT;")
    results = mycursor.fetchall()
    return render_template('index.html', results = results)


@app.route('/add', methods = ['GET', 'POST'])
def add():
    if request.method == 'POST':
        productID = request.form['productID']
        name = request.form['name']
        price = request.form['price']
        category = request.form['category']
        description = request.form['description']
        add_product(productID, name, price, category, description)
    mycursor.execute("SELECT * FROM PRODUCT;")
    results = mycursor.fetchall()
    return render_template('add_product.html', results = results)


@app.route('/edit')
def edit():
    return render_template('edit_product.html')

@app.route('/delete')
def delete():
    return render_template('delete_product.html')

@app.route('/restock')
def restock():
    return render_template('restock.html')

@app.route('/record')
def record():
    return render_template('record_sale.html')

@app.route('/inven')
def inven():
    if request
    mycursor.execute("SELECT * FROM PRODUCT;")
    results = mycursor.fetchall()
    #mycursor.execute("SELECT QuantityAvailable FROM STOCK;")
    #qtyResults = mycursor.fetchall()
    #qtyResults = qtyResults
    return render_template('view_inventory.html', results = results)

