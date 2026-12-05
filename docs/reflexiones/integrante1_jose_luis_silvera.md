# Reflexión Individual — Jose Luis Silvera

**Rol:** Integrante 1 — Lexer y Tokens
**Pregunta asignada:** ¿Qué prompts funcionaron y cuáles no?

---

Bueno a mí me tocó en este proyecto final la primera parte que era la del integrante 1, que debía hacer el lexer, definir los tokens del DSL del termostato, definir las palabras reservadas en el diccionario, etc. Durante el proyecto los primeros prompts que hice fue entender mejor de que iba el proyecto y también hice prompts para poder dividirnos el trabajo entre todos de forma igualitaria.

Uno de los primeros prompts que hice, que no me funcionó, fue "ayúdame a hacer el lexer del termostato". Esto lo único que hizo fue que la IA me diera todo el lexer ya hecho, cuando yo no quería eso porque de nada me sirve que la IA me lo haga todo si quiero entender qué es lo que hace realmente mi parte.

Luego decidí cambiar el prompt porque yo quería tener una decisión en lo que hacía el código, no que la IA lo hiciera todo por mí, entonces lo cambié a "creo que es mejor que me digas qué poner y yo decido si lo quiero colocar en la sección mientras me explicas qué hace eso". Con este prompt pasé de pedir un resultado a pedir un proceso, en vez de decirle a la IA "dame esto" le dije que me ayudara a construir paso a paso y que sea yo el que tome la decisión de ponerlo o no. De esta forma, por ejemplo, en la parte del diccionario aprendí por qué las palabras reservadas no van como reglas separadas sino que van en un diccionario. También aprendí por ejemplo que en la lista de tokens se le pone TIMES_OP y no TIMES porque TIMES ya es una palabra reservada del REPEAT N TIMES, cosa que no habría aprendido si la IA me daba todo el código.

Para asegurarme a mí mismo que había aprendido y no solo copiado todo lo que me daba la IA, cuando terminé el lexer corrí varios programas de prueba y pude explicar qué pasaba línea por línea: por qué umbral salía como ID pero IF salía con su propio tipo, por qué el carácter @ generaba un error con línea y columna, y por qué después del error el lexer seguía tokenizando sin trabarse. Si hubiera aceptado el primer prompt, nada de eso lo habría podido justificar.

Bueno, en este proyecto aprendí que a veces por pereza o por no querer aprender uno simplemente le pide las cosas a la IA y que te las haga sin explicación, y mientras es verdad que te las hace bien, lo que también es cierto es que eso puede llegar a perjudicarme en el futuro. Cuando llegue la defensa oral y el profesor me pregunte por cualquier parte del lexer, voy a poder responderle con mis propias palabras, cosa que no habría pasado con el primer enfoque. Entonces para futuros trabajos trataré de esforzarme más en preguntarle a la IA por los procesos de las cosas y no pedirle resultados sin explicaciones.
