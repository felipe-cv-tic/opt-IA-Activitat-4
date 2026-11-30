# Exercici 3: la temperatura depèn de la tasca

**Objectiu:** comprovar que no hi ha una temperatura «millor»: una tasca de precisió i una de creativitat necessiten valors diferents. També veureu que una temperatura baixa fa el model més consistent, però no el fa encertar més: si no sap fer una tasca, s'equivoca igualment.

**Predicció (abans de començar):** amb quina temperatura creieu que el model encertarà més una multiplicació? I amb quina proposarà noms més variats?

**La vostra predicció:** El model encertara una multiplicació amb quasi qualsevol temperatura, i els noms variats surtiran més amb temperatures altes.

**Script:** aquest exercici no necessita cap paràmetre nou: feu servir `lab.py` tal com el teniu.

1. Deseu els dos prompts en variables de PowerShell. El prompt A mesura la precisió (la resposta correcta és 337491) i el B, la creativitat:

   ```powershell
   $promptA = "Quant fa 487 × 693? Respon només amb el número."
   $promptB = "Dona'm 5 noms originals per a una cafeteria d'informàtics. Respon només amb els noms."
   ```

2. Executeu cada prompt **3 vegades** amb temperatura 0 i **3 vegades** amb temperatura 1.5, i completeu la taula:

   ```powershell
   python lab.py $promptA --vegades 3 --temperature 0
   python lab.py $promptA --vegades 3 --temperature 1.5
   python lab.py $promptB --vegades 3 --temperature 0
   python lab.py $promptB --vegades 3 --temperature 1.5
   ```

| Prompt | Temperatura 0 | Temperatura 1.5 |
| :- | :- | :- |
| A: 487 × 693 (quantes vegades ha encertat?) |0 | 0|
| B: noms de cafeteria (hi ha varietat? són repetits?) | Hi ha varietat, pero son repetits.|Hi ha varietat, i menys repetits |

## Preguntes

1. Amb quina temperatura funciona millor cada tasca? Per què?

   **Resposta:** Aquesta tasca resulta millor amb temperatures altes, ja que el model no repeteix respostes i les considera més abans de donar-les.

2. Quina temperatura triaríeu per a un assistent de codi? I per un generador de noms de projectes o de startups tecnològiques?

   **Resposta:** Per un assistent de codi triaria una temperatura mitja-baixa, i per un generador de noms una temperatura molt més alta.

per a un generador d'idees per a un eslògan?
3. Amb temperatura 0, el model ha donat sempre la mateixa resposta al prompt A? Era correcta? Que una resposta sigui consistent vol dir que sigui correcta? Com resoldríeu aquest problema en una aplicació real?

   **Resposta:** Ha donat la mateixa resposta però no és correcte. Que una resposta sigui consistent no significa que sigui correcte, ja que el model és determinista i donara amb biaxes temperatures les mateixes respostes. La millor forma de solucionar això es que un esser huma tingui la responsabilitat de fer les tasques que si o si han de donar un resultat determinant quan els models no ho poden fer correctament.

