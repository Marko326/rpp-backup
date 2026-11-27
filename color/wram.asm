W2_BgPaletteData  EQU $d000
W2_SprPaletteData EQU $d040

W2_LastBGP  EQU $d080
W2_LastOBP0 EQU $d081
W2_LastOBP1 EQU $d082

; REF-351B: temporary RGB555 doorway-fade work area. The source palette data
; at D000-D07F remains untouched; the scaled 16-palette copy is selected only
; while the ordinary doorway fade is active.
W2_DoorwayFadeTempLow  EQU $d083
W2_DoorwayFadeTempHigh EQU $d084
W2_DoorwayFadeTempR    EQU $d085
W2_DoorwayFadeTempG    EQU $d086
W2_DoorwayFadeTempB    EQU $d087
W2_DoorwayFadeTempOut  EQU $d088
; Bank-2-only pointer scratch; D089-D08A in WRAM bank 1 belongs to unrelated data.
W2_DoorwayFadeScaleTableLow  EQU $d089
W2_DoorwayFadeScaleTableHigh EQU $d08a
W2_DoorwayFadeTwoThirdsBuffer EQU $d100 ; 16 palettes * 4 colors * 2 bytes
W2_DoorwayFadeOneThirdBuffer  EQU $d180 ; 16 palettes * 4 colors * 2 bytes
ASSERT W2_DoorwayFadeTempOut < W2_DoorwayFadeScaleTableLow
ASSERT W2_DoorwayFadeScaleTableHigh < W2_DoorwayFadeTwoThirdsBuffer

; If W2_TileBasedPalettes is set, each number corresponds to a tile. (takes $180 bytes)
; Otherwise this is a 20x18 map of palettes. (takes $168 bytes)
W2_TilesetPaletteMap	EQU $d200
ASSERT LOW(W2_DoorwayFadeTwoThirdsBuffer) == 0
ASSERT LOW(W2_DoorwayFadeOneThirdBuffer) == $80
ASSERT W2_DoorwayFadeTwoThirdsBuffer + $80 == W2_DoorwayFadeOneThirdBuffer
ASSERT W2_DoorwayFadeOneThirdBuffer + $80 == W2_TilesetPaletteMap


; Each number here corresponds to a tile, but this isn't used for
; overworld sprites. I've got a better system for that.
W2_SpritePaletteMap		EQU $d400

; Palette calculations for wTileMap are stored here before vblank.
W2_ScreenPalettesBuffer        EQU $d500 ; 32x6 bytes (DMA-able), $d500-$d5c0

W2_TownMapLoaded               EQU $d700
W2_TileBasedPalettes           EQU $d701
W2_StaticPaletteMapChanged     EQU $d702 ; Set to a number >=3 if palette map is modified, since the window is drawn in thirds. Only for when TileBasedPalettes == 0.
W2_UseOBP1                     EQU $d703 ; If set, sprite palettes 4-7 use OBP1 instead of OBP0

; These are like W2_BgPaletteData/SprPaletteData, but they account for BGP/OBP0/OBP1.
W2_BgPaletteDataBuffer         EQU $d704
W2_SprPaletteDataBuffer        EQU $d744

W2_BgPaletteDataModified       EQU $d784
W2_SprPaletteDataModified      EQU $d785

; Analagous to StaticPaletteMapChanged, but only used between Pre-vblank and
; actual-vblank routines.
W2_StaticPaletteMapChanged_vbl EQU $d786

; Former value of [H_AUTOBGTRANSFERDEST+1]. Should be $98 or $9c.
W2_LastAutoCopyDest            EQU $d787

W2_ForceBGPUpdate              EQU $d788
W2_ForceOBPUpdate              EQU $d789

; Set to 0 when vblank has updated W2_PreVBlankWindowPortion. Used to make sure that the
; pre-vblank routines are in sync with the vblank routines.
W2_UpdatedWindowPortion        EQU $d78a

; Set if a row or column on the map was drawn during the current vblank.
W2_DrewRowOrColumn             EQU $d78b

; TRN-5.62.18: Transform palette state. Bits 0/1 are the short-lived player/enemy
; animation staging flags; bits 2/3 record that the corresponding full 8-byte cache
; was actually populated. The valid bits prevent legacy temporary Transformed status
; uses (notably capture DV preservation) from reading an uninitialized palette cache.
; This reuses the byte that previously cached one stock palette ID.
W2_TransformPaletteStaging     EQU $d78c

; Used by "WindowTransferBgRowsAndColors" function. Analagous to H_VBCOPYBGNUMROWS.
W2_VBCOPYBGNUMROWS             EQU $d78d

; TRN-5.62.18: Transform preserves the user's exact pre-transform CGB palette.
; Cache the complete BG palette rather than trying to reconstruct normal/regional/shiny
; identity after the battle struct has been replaced by the Transform target.
W2_TransformPlayerPalette      EQU $d78e ; 8 bytes
W2_TransformEnemyPalette       EQU $d796 ; 8 bytes

; REF-375J: Gold Dark Cave tile animation working buffer in free color WRAM2.
; This is not saved WRAM1 and must be accessed with rSVBK=2 only.
W2_MortarWaterfallAnimPhase     EQU $d7a0 ; 0..18, matching Gold tileframes
W2_MortarWaterfallSavedSVBK     EQU $d7a1
W2_JohtoWhirlpoolPhase          EQU $d7a2 ; 0..103, eight Gold 13-slot cycles
W2_JohtoSeaPaletteActive        EQU $d7a3 ; transient palette staging ownership
ASSERT W2_JohtoSeaPaletteActive < $d7b0
W2_MortarWaterfallTileBuffer    EQU $d7b0 ; 16 bytes, one 2bpp tile
ASSERT W2_TransformEnemyPalette + 8 <= W2_MortarWaterfallAnimPhase

; In bank 1, the stack starts at $dfff. So, that's also the stack here when bank 2 is
; loaded. Don't use anything too close to there.

; REF-350G: LCD-on ordinary-door BG map staging buffers in WRAM bank 2.
; Each plane is stored as 18 rows x 32 bytes. Only the first 20 bytes per row
; are populated/uploaded; the 12 off-screen columns are deliberately untouched.
; The two 0x240-byte buffers end at $dc80, leaving the bank-2 stack at $dfff clear.
W2_DoorwayAttrMapBuffer EQU $d800
W2_DoorwayTileMapBuffer EQU $da40
ASSERT W2_DoorwayTileMapBuffer == W2_DoorwayAttrMapBuffer + $240
ASSERT W2_DoorwayTileMapBuffer + $240 <= $df00
ASSERT W2_MortarWaterfallTileBuffer + $10 <= W2_DoorwayAttrMapBuffer
