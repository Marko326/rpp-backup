db 40 ; base hp
db 45 ; base attack
db 65 ; base defense
db 90 ; base speed
db 100 ; base special
db PSYCHIC ; species type 1
db FAIRY ; species type 2
MR_MIME_CATCH_RATE EQU 45 ; existing normal species catch rate, form guard only
db MR_MIME_CATCH_RATE ; catch rate
db 136 ; base exp yield
INCBIN "pic/bmon/mr.mime.pic",0,1 ; 66, sprite dimensions
dw MrMimePicFront
dw MrMimePicBack
; move tutor compatibility flags
	m_tutor 8
	m_tutor 9,10,11
; learnset
	tmlearn 1,5,6,8
	tmlearn 9,10,15
	tmlearn 17,18,19,22,24
	tmlearn 25,29,30,31,32
	tmlearn 33,34,40
	tmlearn 41,42,44,45,46
	tmlearn 49,50,55
db BANK(MrMimePicFront)
