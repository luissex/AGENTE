#!/usr/bin/env python3
"""
Script de prueba para verificar que todas las conexiones funcionen correctamente
"""

import sys
import traceback

def test_database_connection():
    """Probar conexión a la base de datos"""
    print("🔍 Probando conexión a la base de datos...")
    try:
        import db_connector
        conn = db_connector.get_connection()
        if conn:
            print("✅ Conexión a la base de datos: EXITOSA")
            
            # Probar una consulta simple
            result = db_connector.execute_query("SELECT COUNT(*) as total FROM estudiantes")
            if result:
                print(f"✅ Consulta de prueba: {result[0]['total']} estudiantes encontrados")
            else:
                print("❌ Error al ejecutar consulta de prueba")
            return True
        else:
            print("❌ No se pudo conectar a la base de datos")
            return False
    except Exception as e:
        print(f"❌ Error de conexión a la base de datos: {e}")
        return False

def test_groq_api():
    """Probar conexión con Groq API"""
    print("\n🔍 Probando conexión con Groq API...")
    try:
        from llm_client import LLMClient
        llm = LLMClient()
        
        # Probar una consulta simple
        response = llm.ask("Hola, ¿puedes responder con 'API funcionando'?")
        if response and "API funcionando" in response:
            print("✅ Conexión con Groq API: EXITOSA")
            print(f"Respuesta de prueba: {response}")
            return True
        else:
            print("❌ La API respondió pero no como se esperaba")
            return False
    except Exception as e:
        print(f"❌ Error de conexión con Groq API: {e}")
        return False

def test_agent():
    """Probar el agente completo"""
    print("\n🔍 Probando agente completo...")
    try:
        from logic_agent import Agent
        agent = Agent()
        
        # Probar con una consulta simple
        result = agent.handle_user_input("¿Cuántos estudiantes hay?")
        if result and "Error" not in result:
            print("✅ Agente funcionando correctamente")
            print(f"Respuesta: {result}")
            return True
        else:
            print(f"❌ Error en el agente: {result}")
            return False
    except Exception as e:
        print(f"❌ Error en el agente: {e}")
        traceback.print_exc()
        return False

def test_database_setup():
    """Verificar que la base de datos tenga datos"""
    print("\n🔍 Verificando datos en la base de datos...")
    try:
        import db_connector
        
        # Verificar tablas principales
        tables = ['estudiantes', 'profesores', 'materias', 'inscripciones', 'calificaciones']
        
        for table in tables:
            result = db_connector.execute_query(f"SELECT COUNT(*) as count FROM {table}")
            if result:
                count = result[0]['count']
                print(f"✅ Tabla {table}: {count} registros")
            else:
                print(f"❌ Error al consultar tabla {table}")
                return False
        
        return True
    except Exception as e:
        print(f"❌ Error al verificar datos: {e}")
        return False

def main():
    """Función principal de pruebas"""
    print("🚀 INICIANDO PRUEBAS DEL SISTEMA")
    print("=" * 50)
    
    tests = [
        ("Base de datos", test_database_connection),
        ("Datos en BD", test_database_setup),
        ("Groq API", test_groq_api),
        ("Agente completo", test_agent)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ Error inesperado en {test_name}: {e}")
            results.append((test_name, False))
    
    # Resumen final
    print("\n" + "=" * 50)
    print("📊 RESUMEN DE PRUEBAS")
    print("=" * 50)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASÓ" if result else "❌ FALLÓ"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nResultado: {passed}/{len(results)} pruebas pasaron")
    
    if passed == len(results):
        print("\n🎉 ¡TODAS LAS PRUEBAS PASARON! El sistema está listo para usar.")
        print("💡 Puedes ejecutar: python main.py")
    else:
        print("\n⚠️  Algunas pruebas fallaron. Revisa los errores arriba.")
        print("💡 Asegúrate de que:")
        print("   - MySQL esté ejecutándose")
        print("   - La base de datos 'colegio_db' exista")
        print("   - El archivo .env tenga las credenciales correctas")
        print("   - Tengas una API key válida de Groq")

if __name__ == "__main__":
    main()
