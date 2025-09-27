**Exercici 4**
Configuració -> Servidor amb 128 GB de RAM i una targeta NVIDIA RTX 4090.
Aquesta pot arribar a assolir una velocitat de còmput de 164.000.000.000 hashes/s = 1,64 * 10^11 hashes/s.

***Apartat A***
Per substitució simple tenim les següents possibilitats: 26! = 4.0329146 * 10^26.

Temps = ( 4.0329146 * 10^26 )/( 1,64 * 10^11 ) = 2,459 * 10^15 s.
Si un any té 3,154 * 10^7 segons/any --> En total la màquina tardaria: (2,459 * 10^15s)/(3,154 * 10^7 s/any) = 7,796 * 10^7 anys.
RESULTAT: 77 960 000 anys.

***Apartat B***
Per permutació simple amb blocs de llargada 10. El nombre total de claus és 10! = 3628800.

Per tant, el temps de càlcul seria bastant rapid = (3.628.000 claus)/(1,64 * 10^11 claus/s) = 2,21 * 10^-5 = 22,1 microsegons.

***Apartat C***
Per Vigenère la combinació dependrà de la longitud de la clau, si aquesta és de longitud K, doncs per cada posició de la clau podríem escollir entre 26 lletres, per tant ens queda un total de 26^k combinacions o hashes.

Si k = 4: 
    T = 456976 claus / 1,64 * 10^11 claus/s = 2,79 microsegons.

Si k = 8:
    T = 208.827.064.576  claus / 1,64 * 10^11 claus/s = 1,88 milisegons.

Si k = 12:
    T = 9,54 * 10^16 claus / 1,64 * 10^11 claus/s = 581.884 s = 6,73 dies.

Si k = 16:
    T = 4,36 * 10^22 claus / 1,64 * 10^11 claus/s = 2,66 * 10^11 = 8.426 anys.

Si k = 20:
    T = 1,99 * 10^28 claus / 1,64 * 10^11 claus/s = 1,21 * 10^17s= 3,85 * 10^9 anys.
