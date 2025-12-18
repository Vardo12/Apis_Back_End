# Ejercicio de práctica para prueba!

Buen dia a todos!

Les dejo aqui la práctica para la uultima prueba de Backend

Tienen que crear una API para este frontend, intenté dejarlo lo mejor comentado posible ya que mi idea no es que trabajen tanto frontend, mucho menos porque estos conceptos no los han visto. Para ello solamente dejaré la prueba para que puedan **consultar datos** y no guardarlos

El API solamente tiene que tener 2 funciones en views:
1. Una función que entregue una persona aleatorio
   - Para eso pueden utilizar la libreria `random` con su funcionalidad `randint`
   - No es necesario el uso de token para esto
   - El frontend deberia hacerse cargo de cambiar el nombre en la página
 
2. Una función que entregue **todas** las personas de la base de datos
   - Necesitamos de un token para esto
   - Por ello tienen que restringir esta petición si no está autenticado


Para la base de datos solamente busco un modelo Persona que tenga nombre y apellido
El frontend deberia de hacerse cargo de todo, tiene funciones para obtener el JWT, para usarlo y para guardarlo en localStorage
Recuerden que para la obtención de token se necesita tener un usuario registrado en la BD (super usuario)

Mucho éxito!