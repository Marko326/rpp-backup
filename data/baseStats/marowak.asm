db 60 ; base hp
db 80 ; base attack
db 110 ; base defense
db 45 ; base speed
db 50 ; base special
db GROUND ; species type 1
db GROUND ; species type 2
MAROWAK_CATCH_RATE EQU 75
db MAROWAK_CATCH_RATE ; catch rate
db 124 ; base exp yield
INCBIN "pic/bmon/marowak.pic",0,1 ; 66, sprite dimensions
dw MarowakPicFront
dw MarowakPicBack
; move tutor compatibility flags
	m_tutor 0
	m_tutor 9,10,12
; learnset
	tmlearn 1,3,5,6,8
	tmlearn 9,10,11,12,13,14,15,16 ; REF-372: align TM12 with US Red
	tmlearn 17,18,19
	tmlearn 26,27,28,31,32
	tmlearn 34,36,37,38,40
	tmlearn 41,44,48
	tmlearn 50,54
db BANK(MarowakPicFront)
