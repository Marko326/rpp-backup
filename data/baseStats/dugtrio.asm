db 35 ; base hp
db 100 ; base attack
db 50 ; base defense
db 120 ; base speed
db 70 ; base special
db GROUND ; species type 1
db GROUND ; species type 2
DUGTRIO_CATCH_RATE EQU 50
db DUGTRIO_CATCH_RATE ; catch rate
db 153 ; base exp yield
INCBIN "pic/bmon/dugtrio.pic",0,1 ; sprite dimensions
dw DugtrioPicFront
dw DugtrioPicBack
; move tutor compatibility flags
	m_tutor 0
	m_tutor 12
; learnset
	tmlearn 6,8
	tmlearn 9,10,15
	tmlearn 20
	tmlearn 26,27,28,31,32
	tmlearn 34,36
	tmlearn 41,44,48
	tmlearn 50,51
db BANK(DugtrioPicFront)
