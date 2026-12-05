; Stable local Johto ID -> compact active map slot, 256 bytes.
; Stable IDs 0..4, 125 (slot 5), 5 (slot 6), 6 (slot 7), 7 (slot 8) are active.
; This is not a legacy alias table; never make Kanto $E7/$F4/etc. into maps.
; An invalid ID must never select the first/header default row.
JohtoStableIDToActiveSlot::
	db JOHTO_NEW_BARK_LOCAL_ID, JOHTO_ROUTE_29_LOCAL_ID, JOHTO_CHERRYGROVE_LOCAL_ID, JOHTO_ROUTE_30_LOCAL_ID, JOHTO_ROUTE_31_LOCAL_ID, 6, 7, 8, 13, 14, 15, 16, 17, 18, 19, 20 ; $00-$0f
	db 12, 22, 21, 11, 10, 26, 27, 28, 29, 30, 31, 32, 33, 34, 53, 170 ; $10-$1f (+Olivine Center slot53)
	db 204, 205, 206, 207, 208, 209, 210, 211, 212, 169, 54, 213, 214, 215, 124, 125 ; $20-$2f (+Cianwood Center slot54)
	db 126, 127, 128, 129, 74, 75, 76, 78, 77, 79, 80, 81, 156, 157, 35, 36 ; $30-$3f (IDs62/63 gate/Route42)
	db 37, 38, 40, 39, 41, 42, 65, 43, 44, 45, 46, 216, 171, 55, 217, 218 ; $40-$4f (+Mahogany Center slot55)
	db 172, 173, 219, 220, 221, 56, 222, 136, 137, 138, 139, 70, 71, 72, 73, 66 ; $50-$5f (Blackthorn Center stable ID85 -> slot56)
	db 67, 69, 68, 64, 82, 83, 9, 23, 24, 25, 48, 223, 130, 131, 132, 133 ; $60-$6f (ID99 Dark Cave Blackthorn -> slot64); Dragon Den 100/101 -> slots82/83
	db 134, 135, 57, 58, 109, 174, 175, 176, 177, 178, 179, 47, 180, 5, 181, 182 ; $70-$7f (Union Cave B1F ID114 slot57, B2F ID115 slot58)
	db 183, 184, 165, 185, 186, 50, 187, 49, 188, 189, 190, 166, 167, 191, 192, 193 ; $80-$8f (Violet Center ID133 slot50; Azalea Center ID135 slot49)
	db 194, 195, 51, 196, 197, 149, 150, 151, 152, 153, 154, 155, 198, 199, 112, 113 ; $90-$9f (Goldenrod Center ID146 slot51)
	db 52, 200, 201, 202, 168, 203, 110, 111, 114, 115, 116, 117, 118, 119, 120, 121 ; $a0-$af (+Ecruteak Center slot52)
	db 122, 61, 62, 140, 141, 142, 143, 144, 59, 60, 145, 146, 147, 148, 63, 123 ; $b0-$bf (Burned Tower 1F/B1F IDs177/178 slots61/62; Slowpoke Well 184/185 slots59/60)
	db 88, 85, 89, 90, 86, 101, 102, 103, 104, 105, 106, 107, 108, 87, 92, 158 ; $c0-$cf (Victory Road ID206 -> slot92)
	db 159, 160, 161, 162, 163, 164, 93, 94, 95, 96, 97, 98, 99, 100, 84, 91 ; $d0-$df (Crystal DragonShrine ID222 -> slot84)
	db JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT ; $e0-$ef
	db JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT, JOHTO_INVALID_ACTIVE_SLOT ; $f0-$ff
JohtoStableIDToActiveSlotEnd::
ASSERT JohtoStableIDToActiveSlotEnd - JohtoStableIDToActiveSlot == JOHTO_STABLE_ID_TABLE_SIZE
; Active-slot router cardinality must match region_map_constants.asm and descriptors.
ASSERT NUM_JOHTO_ACTIVE_MAPS == 224

; Input E=stable Johto ID. Output E=compact active slot or $ff.
; Preserves BC, HL and D. A/flags are volatile. When called using callab,
; use E for the result, NOT A/carry (Bankswitch can overwrite them).
; The 16-bit index handles the full 0..255 input range without wrapping.
GetJohtoActiveSlot::
	push bc
	push hl
	ld l, e
	ld h, 0
	ld bc, JohtoStableIDToActiveSlot
	add hl, bc
	ld a, [hl]
	; An unregistered or malformed slot must not reach any data array.
	cp NUM_JOHTO_ACTIVE_MAPS
	jr c, .valid
	ld a, JOHTO_INVALID_ACTIVE_SLOT
.valid
	ld e, a
	pop hl
	pop bc
	ret
