db 50 ; base hp
db 85 ; base attack
db 55 ; base defense
db 90 ; base speed
db 65 ; base special
db FIRE ; species type 1
db FIRE ; species type 2
PONYTA_CATCH_RATE EQU 190 ; existing normal species catch rate, form guard only
db PONYTA_CATCH_RATE ; catch rate
db 152 ; base exp yield
INCBIN "pic/bmon/ponyta.pic",0,1 ; 66, sprite dimensions
dw PonytaPicFront
dw PonytaPicBack
; move tutor compatibility flags
	m_tutor 0
	m_tutor 0
; learnset
	tmlearn 5,6,7,8
	tmlearn 9,10,16
	tmlearn 22
	tmlearn 31,32
	tmlearn 33,34,37,38,39,40
	tmlearn 44
	tmlearn 50,54
db BANK(PonytaPicFront)
