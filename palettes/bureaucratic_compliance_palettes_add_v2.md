# Bureaucratic-compliance palettes -- addendum v2 (2026-10-19, CEAR v1.0.31): memory-totem palettes for HH for EJ residents and for truckers

## Method (rule before run; hh_palette_vqa.py v0.1)
The Hong Kong and Indigenous palettes in the main document were built from screencaps TL chose as collective-memory totems. The two
palettes below follow the same route with the measurable half made explicit: VQA names the region in each screencap that holds the
memory (a church fan, a reflective stripe), and hh_palette_vqa.py samples that region's most significant colour mode -- significance =
chroma x spatial coherence x rarity -- instead of the k-means dominant. Rarity is the point: the colours that persist in memory are
seldom the colours with the most pixels. Six colours per palette, pairwise CIE76 distance >= 25 (anti-hue-crowding), at least two
lightness steps of 20 L (lightness ladder), complementary pairs preferred (directive 8).

## Screencap list (TL or Gemini to capture; the sandbox has no image fetch)
Residents (Hudson Hill, Woodville, West Savannah, Ogeechee corridor):
  R1 Hudson Hill Community Center frontage; R2 a Westside church interior with hand fans in the pews; R3 Savannah grey brick with
  Spanish moss (Factors Walk or any Westside wall); R4 the Garden City terminal gate seen from Augusta Avenue (containers and cranes
  as the daily horizon); R5 a Savannah shrimp boat or river-tannin shoreline; R6 a porch with a painted haint-blue ceiling.
Truckers (drayage, I-16 / GA-21 / Jimmy DeLoach):
  T1 a gas-station cooler shelf with strawberry protein shakes (Fig. 18's accidental cue); T2 CB radio and dash LEDs at night;
  T3 DOT reflective conspicuity tape on a chassis; T4 a Peterbilt or Freightliner hood in the corridor's common red or white;
  T5 the green overhead guide signs and amber work-zone boards on GA-21; T6 a truck-stop lot at dawn (sodium light on diesel haze).

## Provisional seed palettes (reasoned, NOT yet VQA-sampled; each entry is replaced by the sampled hex once its screencap exists)
Residents (six): haint blue #9ec2c9 | Savannah grey brick #8c8278 | live-oak and moss green-grey #6b7d5e | church-fan purple #6a3d7a |
  marsh-gold cordgrass #c9a23a | river-tannin brown #4a3321.  Lightness ladder: 21 -> 40 -> 50 -> 55 -> 68 -> 76 (L approx.).
Truckers (six): strawberry-shake pink #e8a0b4 | CB-LED amber #ff9f1c | conspicuity-tape silver #d9d9d9 | Peterbilt red #b3121b |
  guide-sign green #0b6e4f | diesel-dawn blue #2c3e5c.  Lightness ladder: 28 -> 38 -> 42 -> 70 -> 74 -> 86 (L approx.).
Both lists satisfy the pairwise-distance and ladder rules on paper; the run replaces them with measured values and provenance.

## Where they go
hh_style.py gains two named palettes, `residents_v1` and `truckers_v1`, after the sampled CSVs exist (palettes\palette_residents_v1.csv,
palettes\palette_truckers_v1.csv). Figures that address a constituency draw from its palette; figures that compare the two use one
colour from each as the complementary pair. The main document's Hong Kong and Indigenous sections are unchanged.
