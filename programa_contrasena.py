diccionario_usuarios= {"Mario" : "141191", 
                       "Luigi" : "123456",
                       "Peach" : "password",
                       "Bowser" : "qwerty",
                       "Yoshi" : "abc123"}
intentos = 0
print("¡Bienvenido al sistema de inicio de sesión!")
while intentos < 3:
        input_nombre = input("Ingrese su nombre de usuario: ")
        if input_nombre in list(diccionario_usuarios.keys()):
            password_usuario=diccionario_usuarios[input_nombre]
            input_password = input("Ingrese su contraseña: ")
            if input_password == password_usuario:
                print("Inicio de sesión exitoso. ¡Bienvenido, " + input_nombre + "!")
                borrar = input("¿Desea eliminar su cuenta del sistema? (si/no): ").lower()
                if borrar == "si":
                    confirmar = input(f"¿Está seguro de que desea eliminar a {input_nombre}? (si/no): ").lower()
                    if confirmar == "si":
                        del diccionario_usuarios[input_nombre]
                        print("Cuenta eliminada con éxito. Saliendo del sistema.")
                    else:
                        print("Operación cancelada.")
                break
            else:
                intentos = intentos + 1
                print("Contraseña incorrecta. Inténtalo de nuevo, llevas " + str(intentos) + " intento(s).")
        else:  
            print("Nombre de usuario no encontrado. ¿Quieres registrarte?")
            input_restpuesta = input("¿si o no?")
            if input_restpuesta == "si":
                input_nombre_usuario = input("Ingrese nuevo usuario")
                input_password_usuario = input ("Ingrese nueva contraseña")
                diccionario_usuarios[input_nombre_usuario] = input_password_usuario
            else:
                print("Tenga bonito dia")
                break