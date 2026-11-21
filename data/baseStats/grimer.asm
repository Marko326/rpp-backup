db 80 ; base hp
db 80 ; base attack
db 50 ; base defense
db 25 ; base speed
db 40 ; base special
db POISON ; species type 1
db POISON ; species type 2
GRIMER_CATCH_RATE EQU 190
db GRIMER_CATCH_RATE ; catch rate
db 90 ; base exp yield
INCBIN "pic/bmon/grimer.pic",0,1 ; 55, sprite dimensions
dw GrimerPicFront
dw GrimerPicBack
; move tutor compatibility flags
	m_tutor 5
	m_tutor 9,10,11
; learnset
	tmlearn 6,8
	tmlearn 9,10 ; REF-372: align TM12 with US Red
	tmlearn 21,24
	tmlearn 25,28,31,32
	tmlearn 34,36,37,38
	tmlearn 44,47,48
	tmlearn 50,54
db BANK(GrimerPicFront)
