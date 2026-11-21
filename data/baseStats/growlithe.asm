db 55 ; base hp
db 70 ; base attack
db 45 ; base defense
db 60 ; base speed
db 50 ; base special
db FIRE ; species type 1
db FIRE ; species type 2
GROWLITHE_CATCH_RATE EQU 190
db GROWLITHE_CATCH_RATE ; catch rate
db 91 ; base exp yield
INCBIN "pic/bmon/growlithe.pic",0,1 ; 55, sprite dimensions
dw GrowlithePicFront
dw GrowlithePicBack
; move tutor compatibility flags
	m_tutor 0
	m_tutor 12
; learnset
	tmlearn 6,8
	tmlearn 9,10,16
	tmlearn 18,22,23
	tmlearn 28,32
	tmlearn 33,34,37,38,39,40
	tmlearn 41,44
	tmlearn 50,54
db BANK(GrowlithePicFront)
