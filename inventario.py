# Sistema de Gestión de Inventario
# Módulo refactorizado para pruebas unitarias

unit_price = {}
description = {}
stock = {}

def agregar_producto(p_no, p_pr, p_desc, p_stock):
    if p_no in unit_price:
        return False
    if p_stock < 0:
        p_stock = 0
    unit_price[p_no] = p_pr
    description[p_no] = p_desc
    stock[p_no] = p_stock
    return True

def eliminar_producto(p_no):
    if p_no in unit_price:
        unit_price.pop(p_no)
        description.pop(p_no)
        stock.pop(p_no)
        return True
    return False

def editar_producto(p_no, p_pr, p_desc, p_stock):
    if p_no in unit_price:
        unit_price[p_no] = p_pr
        description[p_no] = p_desc
        stock[p_no] = p_stock
        return True
    return False

def calcular_total_con_impuesto(total):
    impuesto = round(0.13 * total, 2)
    total_con_impuesto = round(total + impuesto, 2)
    return total_con_impuesto

def verificar_stock(p_no):
    if p_no in stock:
        if stock[p_no] > 0:
            return True
    return False