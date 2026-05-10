import unittest
import openpyxl
from datetime import datetime
from openpyxl.styles import PatternFill, Font
import inventario
import test_inventario

# Crear o cargar el archivo Excel
try:
    wb = openpyxl.load_workbook("reporte_pruebas.xlsx")
    ws = wb.active
except FileNotFoundError:
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Reporte de Pruebas"
    ws.append(["Fecha", "Hora", "Prueba", "Resultado", "Mensaje"])
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E79")

# Ejecutar pruebas y capturar resultados
loader = unittest.TestLoader()
suite = loader.loadTestsFromTestCase(test_inventario.TestInventario)

for test in suite:
    result = unittest.TestResult()
    test.run(result)
    
    fecha = datetime.now().strftime("%Y-%m-%d")
    hora = datetime.now().strftime("%H:%M:%S")
    nombre = test._testMethodName
    
    if result.wasSuccessful():
        estado = "PASO"
        mensaje = "-"
        color = "C6EFCE"
    else:
        estado = "FALLO"
        mensaje = str(result.failures[0][1]) if result.failures else str(result.errors[0][1])
        color = "FFC7CE"
    
    fila = ws.max_row + 1
    ws.append([fecha, hora, nombre, estado, mensaje])
    ws.cell(row=fila, column=4).fill = PatternFill("solid", fgColor=color)

ws.column_dimensions["A"].width = 15
ws.column_dimensions["B"].width = 12
ws.column_dimensions["C"].width = 40
ws.column_dimensions["D"].width = 15
ws.column_dimensions["E"].width = 50

wb.save("reporte_pruebas.xlsx")
print("Reporte generado: reporte_pruebas.xlsx")
import os
os.startfile("reporte_pruebas.xlsx")