# Pruebas unitarias - Sistema de Gestión de Inventario
import unittest
import inventario

class TestInventario(unittest.TestCase):

    def setUp(self):
        # Limpiar los diccionarios antes de cada prueba
        inventario.unit_price.clear()
        inventario.description.clear()
        inventario.stock.clear()

        # CP-001: Agregar un producto correctamente
    def test_agregar_producto(self):
        resultado = inventario.agregar_producto(1, 10.99, "Tornillo", 50)
        self.assertTrue(resultado)
        self.assertEqual(inventario.unit_price[1], 10.99)
        self.assertEqual(inventario.description[1], "Tornillo")
        self.assertEqual(inventario.stock[1], 50)

        # CP-002: Agregar producto con stock negativo
    def test_agregar_producto_stock_negativo(self):
        resultado = inventario.agregar_producto(2, 5.99, "Tuerca", -10)
        self.assertTrue(resultado)
        self.assertEqual(inventario.stock[2], 0)

     # CP-003: Eliminar un producto existente
    def test_eliminar_producto(self):
        inventario.agregar_producto(3, 15.00, "Tubo", 20)
        resultado = inventario.eliminar_producto(3)
        self.assertTrue(resultado)
        self.assertNotIn(3, inventario.unit_price)
        
        # CP-004: Eliminar un producto que no existe
    def test_eliminar_producto_inexistente(self):
        resultado = inventario.eliminar_producto(999)
        self.assertFalse(resultado)

       # CP-005: Calcular total con impuesto
    def test_calcular_total_con_impuesto(self):
        resultado = inventario.calcular_total_con_impuesto(100)
        self.assertEqual(resultado, 113.0)

         # CP-006: Verificar stock disponible
    def test_verificar_stock(self):
        inventario.agregar_producto(4, 8.50, "Clavo", 10)
        resultado = inventario.verificar_stock(4)
        self.assertTrue(resultado)

    # CP-007: Verificar stock agotado
    def test_verificar_stock_agotado(self):
        inventario.agregar_producto(5, 3.00, "Arandela", 0)
        resultado = inventario.verificar_stock(5)
        self.assertFalse(resultado)

if __name__ == '__main__':
    unittest.main()


