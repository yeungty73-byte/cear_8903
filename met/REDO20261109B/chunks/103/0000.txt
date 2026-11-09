## METHOD_NOTES add FS -- 2026-10-19 18:20 CDT (19:20 EDT) (CEAR v1.0.31)  [private]
### Residents palette v1: sampled, not seeded (hh_palette_vqa rule P4 amended to P4')
TL supplied five screencaps: the Hudson Hill pallet build (organiser in a purple blouse), two frames of Containment (PBS Independent Lens;
Savannah River fog, a fisherman in a life vest), Broughton Street in 1960, and a woman in a sweetgrass hat and shawl under live oaks.
First pass with P4 as written failed in an instructive way: inside a named box the rarity term picked the rarest high-chroma bin, which
was the YouTube progress bar (#fe0035) in two boxes and a face in a third. Rule P4' (fixed now, in v0.1.1): inside a named region
significance = chroma x coherence x share -- the box has already done the rarity work -- and video-player chrome is excluded from every
box. Thirteen regions were sampled; six were kept under P3 (CIE76 >= 25 pairwise; minimum 28.5 between teal and fog) with the ladder
rule restated as 'three distinct 20-L bands occupied' (bands 1, 2, 4 here), because the consecutive-gap form rejects any palette with
two mid-tones, which is most real palettes. Picks (hex, L, share of frame): rust shawl #4f2513 L20 0.8 per cent; purple blouse #704481
L36 1.5 per cent; river fog #63696d L44 9.6 per cent; sweetgrass sienna #a25323 L44 0.1 per cent; Broughton teal #3a7457 L44 0.5 per cent;
1960 sedan mint #c9d5cc L84 2.0 per cent. Four of six are under 2 per cent of their frame, which is the point of the method. Dropped:
yellow sneaker (grass bleed, box too small), plum shirt (shadow), pink facade (read khaki). palettes\palette_residents_v1.csv carries
provenance; the PNG shows the ladder. Truckers palette: no screencaps yet (T1-T6).
### Whom HH for EJ would celebrate (TL's question; web-grounded)
Anna Colquitt Hunter founded the Historic Savannah Foundation in 1955 to stop the Davenport House becoming a parking lot; the movement
saved about 1,100 buildings in the white downtown squares. W. W. Law (1923-2002), Savannah NAACP president 1950-1976, led the wade-ins at
Tybee, the Kress and Woolworth sit-ins, and the eighteen-month Broughton Street boycott, then founded the Ralph Mark Gilbert Civil Rights
Museum, the King-Tisdell Cottage, the Beach Institute, the Negro Heritage Trail, and restored Laurel Grove South. For Westside
constituencies the 1960 Broughton Street frame is the boycott's street, not nostalgia; the teal storefront in the palette reads that way.
Hudson Hill itself is named for Rev. A. Hudson of Friendship Baptist (1895); it grew after 1939 annexation on port and industry
employment, with Mutual Fertilizer duplexes, the Union Bag village and WWII shipyard housing (Clearview, Bayview) -- the housing stock
is the port's own. Rule for the TeX: the constituency's figures are Law, Hudson, and the living organisers in TL's first screencap;
Hunter is context for the downtown that the port corridor was made to serve.
### Run failures this turn
EPD ingest: the for /r loop set nothing, so the two spreadsheets are not under %CEAR_DBX%\open_data\ with those names; the block
below finds them anywhere under the profile with where /r. AIS: the head of met\ais_bulk_index_v1.csv printed nothing and the 2024
zip HEAD is 404; the file list must be inspected before any clip; findstr on the CSV replaces the python one-liner.
