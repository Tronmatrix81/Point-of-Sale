import sys
import sqlite3
from PyQt6.QtWidgets import QApplication, QMainWindow, QTableWidgetItem, QMessageBox, QDialog
from PyQt6 import uic # To read .ui files

class charge_window(QDialog):
    def __init__(self, totalPrice):
        super().__init__()
        uic.loadUi("charge_window.ui", self)

        self.total=totalPrice
        self.charge_total_lbl.setText(f"Total a cobrar: ${self.total:.2f}")

        self.payment_txt.textChanged.connect(self.calculate_change)
        self.confirm_btn.clicked.connect(self.process_payment)

    def calculate_change(self):
        paymentText=self.payment_txt.text().strip()

        if not paymentText:
            self.change_lbl.setText("Su cambio: $0.00")
            return
        
        try:
            payment=float(paymentText)
            change=payment-self.total

            if change<0:
                self.change_lbl.setText("Falta dinero")
            else:
                self.change_lbl.setText(f"Su cambio: ${change:.2f}")

        except ValueError:
            # If not integer, ignore
            pass
    
    def process_payment(self):
        self.accept()

class sales_window(QMainWindow):
    def __init__(self):
        super().__init__()
        
        uic.loadUi("sales_window.ui", self) # Loads ui file
        self.setWindowTitle("Punto de Venta - Módulo de Caja")

        # Variable to keep money count
        self.sale_total=0.0

        # Bind F2
        self.charge_btn.clicked.connect(self.open_charge_window)

        # Link button to function
        self.barcode_txt.returnPressed.connect(self.search_product)
        self.search_btn.clicked.connect(self.search_product)

    def search_product(self):
        # Get barcode_txt string
        barcode=self.barcode_txt.text().strip()

        if not barcode:
            return
        
        # Search in database
        connection=sqlite3.connect("pos.db")
        cursor=connection.cursor()

        try:
            cursor.execute("SELECT descripcion, precio_venta FROM Productos WHERE codigo_barras = ?", (barcode,))
            product=cursor.fetchone()
        except sqlite3.Error as e:
            QMessageBox.critical(self, "Error de Base de Datos", f"Hubo un problema: {e}")
            product=None
        finally:
            connection.close()

        if product:
            description=product[0]
            price=product[1]

            # Checks if product already is on table
            existingRow=-1 # Assumes there ist't

            for row in range(self.product_table.rowCount()):
                itemBarcode=self.product_table.item(row, 0) # Reads row 0 barcode
                if itemBarcode.text()==barcode:
                    existingRow=row # Save current row
                    break

            if existingRow>=0:
                # Read quantity
                currentQuantity=int(self.product_table.item(existingRow, 3).text())
                newQuantity=currentQuantity+1
                newTotal=newQuantity*price

                self.product_table.setItem(existingRow, 3, QTableWidgetItem(str(newQuantity)))
                self.product_table.setItem(existingRow, 4, QTableWidgetItem(f"${newTotal:.2f}"))

                self.sale_total += price
            else:
                quantity=1
                totalPrice=price*quantity
    
                # Add to table
                self.add_table_file(barcode, description, price, quantity, totalPrice)
                self.sale_total += totalPrice

            # Update total
            self.total_lbl.setText(f"Total: ${self.sale_total:.2f}")

            # Clear search bar
            self.barcode_txt.clear()
        else:
            QMessageBox.warning(self, "Error", "Producto no encontrado en el inventario.")
            self.barcode_txt.selectAll()

    def add_table_file(self, barcode, description, price, quantity, totalPrice):
        # Check number of rows in table
        actualRow=self.product_table.rowCount()

        # Add empty row at the end
        self.product_table.insertRow(actualRow)

        # Fill cells (PyQt requires all to be text in order to show it)
        self.product_table.setItem(actualRow, 0, QTableWidgetItem(barcode))
        self.product_table.setItem(actualRow, 1, QTableWidgetItem(description))
        self.product_table.setItem(actualRow, 2, QTableWidgetItem(f"${price:.2f}"))
        self.product_table.setItem(actualRow, 3, QTableWidgetItem(str(quantity)))
        self.product_table.setItem(actualRow, 4, QTableWidgetItem(f"${totalPrice:.2f}"))

    def open_charge_window(self):
        # Cant charge if total is 0
        if self.sale_total<=0:
            QMessageBox.warning(self, "Aviso", "No hay producto a la venta.")
            return
        
        chargeWindow=charge_window(self.sale_total)
        result=chargeWindow.exec()

        if result==QDialog.DialogCode.Accepted:
            QMessageBox.information(self, "Exito", "Venta registrada con exito")

            # Cleans table and total for next sale
            self.product_table.setRowCount(0)
            self.sale_total=0.0
            self.total_lbl.setText("Total: $0.00")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = sales_window()
    window.showMaximized() 
    sys.exit(app.exec())