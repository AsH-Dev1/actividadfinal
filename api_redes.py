import requests
import unittest

BASE_URL = "https://reqres.in/api/users"

class TestDispositivosRed(unittest.TestCase):

    def test_1_listar_get(self):
        respuesta = requests.get(BASE_URL)
        self.assertEqual(respuesta.status_code, 200)
        print("\nGET (Listar) exitoso:", respuesta.json())

    def test_2_agregar_post(self):
        datos = {"name": "Router Principal", "job": "Gateway"}
        respuesta = requests.post(BASE_URL, json=datos)
        self.assertEqual(respuesta.status_code, 201) 
        print("\nPOST (Alta) exitoso:", respuesta.json())

    def test_3_actualizar_put(self):
        datos = {"name": "Switch Modificado", "job": "Distribución"}
        respuesta = requests.put(f"{BASE_URL}/2", json=datos)
        self.assertEqual(respuesta.status_code, 200)
        print("\nPUT (Modificar) exitoso:", respuesta.json())

    def test_4_eliminar_delete(self):
        respuesta = requests.delete(f"{BASE_URL}/2")
        self.assertEqual(respuesta.status_code, 204) 
        print("\nDELETE (Baja) exitoso. Código:", respuesta.status_code)

if __name__ == '__main__':
    unittest.main(verbosity=2)
