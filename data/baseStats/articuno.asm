db 90 ; base hp
db 85 ; base attack
db 100 ; base defense
db 85 ; base speed
db 125 ; base special
db ICE ; species type 1
db FLYING ; species type 2
ARTICUNO_CATCH_RATE EQU 3 ; existing normal species catch rate, form guard only
db ARTICUNO_CATCH_RATE ; catch rate
db 215 ; base exp yield
INCBIN "pic/bmon/articuno.pic",0,1 ; 77, sprite dimensions
dw ArticunoPicFront
dw ArticunoPicBack
; move tutor compatibility flags
	m_tutor 0
	m_tutor 12
; learnset
	tmlearn 4,6
	tmlearn 9,10,11,12,13,14,15 ; REF-372: align TM12 with US Red
	tmlearn 0
	tmlearn 31,32
	tmlearn 33,34,39
	tmlearn 41,44,46
	tmlearn 50,52
db BANK(ArticunoPicFront)
