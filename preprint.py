from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, black
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.platypus.flowables import HRFlowable

# Setup document
doc = SimpleDocTemplate(
    "vinegar_rna_preprint.pdf",
    pagesize=letter,
    topMargin=1*inch,
    bottomMargin=1*inch,
    leftMargin=1.25*inch,
    rightMargin=1.25*inch
)

styles = getSampleStyleSheet()

# Custom styles
title_style = ParagraphStyle(
    'CustomTitle',
    parent=styles['Title'],
    fontSize=16,
    leading=20,
    spaceAfter=6,
    alignment=TA_CENTER,
    fontName='Times-Bold'
)

author_style = ParagraphStyle(
    'Author',
    parent=styles['Normal'],
    fontSize=11,
    leading=14,
    alignment=TA_CENTER,
    fontName='Times-Roman',
    spaceAfter=4
)

affiliation_style = ParagraphStyle(
    'Affiliation',
    parent=styles['Normal'],
    fontSize=9,
    leading=12,
    alignment=TA_CENTER,
    fontName='Times-Italic',
    spaceAfter=4,
    textColor=HexColor('#444444')
)

date_style = ParagraphStyle(
    'Date',
    parent=styles['Normal'],
    fontSize=9,
    leading=12,
    alignment=TA_CENTER,
    fontName='Times-Roman',
    spaceAfter=20,
    textColor=HexColor('#666666')
)

abstract_heading = ParagraphStyle(
    'AbstractHeading',
    parent=styles['Normal'],
    fontSize=11,
    fontName='Times-Bold',
    alignment=TA_CENTER,
    spaceAfter=6,
    spaceBefore=12
)

abstract_style = ParagraphStyle(
    'Abstract',
    parent=styles['Normal'],
    fontSize=10,
    leading=13,
    fontName='Times-Roman',
    alignment=TA_JUSTIFY,
    leftIndent=36,
    rightIndent=36,
    spaceAfter=6
)

keywords_style = ParagraphStyle(
    'Keywords',
    parent=styles['Normal'],
    fontSize=9,
    leading=12,
    fontName='Times-Italic',
    leftIndent=36,
    rightIndent=36,
    spaceAfter=20
)

section_heading = ParagraphStyle(
    'SectionHeading',
    parent=styles['Heading2'],
    fontSize=12,
    fontName='Times-Bold',
    spaceBefore=18,
    spaceAfter=8,
    alignment=TA_LEFT
)

subsection_heading = ParagraphStyle(
    'SubsectionHeading',
    parent=styles['Heading3'],
    fontSize=11,
    fontName='Times-BoldItalic',
    spaceBefore=12,
    spaceAfter=6,
    alignment=TA_LEFT
)

body_style = ParagraphStyle(
    'Body',
    parent=styles['Normal'],
    fontSize=10.5,
    leading=14,
    fontName='Times-Roman',
    alignment=TA_JUSTIFY,
    spaceAfter=8,
    firstLineIndent=24
)

body_first = ParagraphStyle(
    'BodyFirst',
    parent=body_style,
    firstLineIndent=0
)

ref_style = ParagraphStyle(
    'Reference',
    parent=styles['Normal'],
    fontSize=9,
    leading=12,
    fontName='Times-Roman',
    leftIndent=24,
    firstLineIndent=-24,
    spaceAfter=4
)

note_style = ParagraphStyle(
    'Note',
    parent=styles['Normal'],
    fontSize=9,
    leading=12,
    fontName='Times-Italic',
    alignment=TA_CENTER,
    spaceAfter=12,
    textColor=HexColor('#555555')
)

footer_style = ParagraphStyle(
    'Footer',
    parent=styles['Normal'],
    fontSize=8,
    leading=10,
    fontName='Times-Roman',
    alignment=TA_CENTER,
    textColor=HexColor('#888888')
)

# Build story
story = []

# Preprint notice
story.append(Paragraph("PREPRINT (Not peer reviewed)", note_style))
story.append(Spacer(1, 8))

# Title
story.append(Paragraph(
    "Acetic Acid as a Topical RNA Denaturant: A Proposed Mechanism for "
    "Vinegar's Efficacy in Attenuating the UV-Induced Inflammatory Response",
    title_style
))
story.append(Spacer(1, 16))

# Author
story.append(Paragraph("John Evans", author_style))
story.append(Paragraph("Independent Researcher", affiliation_style))
story.append(Paragraph("Corresponding author: jakepevans@gmail.com", affiliation_style))
story.append(Paragraph("ORCID: 0009-0007-2567-9362", affiliation_style))
story.append(Paragraph("February 2026", date_style))

# Divider
story.append(HRFlowable(width="60%", thickness=0.5, color=HexColor('#CCCCCC')))
story.append(Spacer(1, 8))

# A note before the abstract
note_text = (
    '<i>A note to the reader: Vinegar is cheap, widely available, and has been used as a folk remedy for '
    'sunburn for generations. The mechanism proposed here is new, but the remedy is ancient. If this '
    'hypothesis is correct, it means that effective relief from one of the most common forms of human '
    'suffering has been sitting in kitchen cabinets worldwide, and we simply lacked the molecular framework '
    'to explain why it works. This paper is published as a preprint in the interest of making the '
    'hypothesis available for testing and discussion as quickly as possible. People should not have to '
    'suffer needlessly while we wait for formal validation of what many already know from experience.</i>'
)
story.append(Paragraph(note_text, ParagraphStyle(
    'Preface',
    parent=body_style,
    fontSize=9.5,
    leading=13,
    fontName='Times-Italic',
    leftIndent=24,
    rightIndent=24,
    spaceAfter=16,
    firstLineIndent=0,
    textColor=HexColor('#333333')
)))

story.append(HRFlowable(width="60%", thickness=0.5, color=HexColor('#CCCCCC')))
story.append(Spacer(1, 4))

# Abstract
story.append(Paragraph("Abstract", abstract_heading))

abstract_text = (
    "Vinegar has been used as a folk remedy for sunburn for centuries, yet its mechanism of action remains "
    "poorly characterized in the dermatological literature. Existing explanations invoke pH modulation and "
    "nonspecific anti-inflammatory properties, neither of which adequately accounts for the rapid onset of "
    "relief reported by users. Recent work by Vind et al. (2024) has demonstrated that the acute sunburn "
    "response is driven primarily by RNA damage rather than DNA damage, mediated through the ribotoxic "
    "stress response (RSR) via ZAK-alpha activation. Separately, earlier work by Bernard et al. (2012) "
    "established that UV-damaged noncoding RNA acts as a damage-associated molecular pattern (DAMP), "
    "triggering innate immune signaling through TLR3. Independent of these findings, acetic acid has been "
    "shown to be a potent RNA denaturant, capable of cleaving intramolecular hydrogen bonds in RNA more "
    "effectively than formaldehyde or urea (Sumitomo et al., 2009). This paper proposes that topical "
    "application of dilute acetic acid attenuates the UV-induced inflammatory response by denaturing "
    "damaged RNA at the site of injury, thereby disrupting the molecular signals that initiate the "
    "inflammatory cascade. This mechanism, if validated, would reframe vinegar not as a symptomatic "
    "palliative but as a direct intervention in the signaling pathway responsible for sunburn inflammation. "
    "A straightforward experimental protocol for validation is proposed."
)
story.append(Paragraph(abstract_text, abstract_style))

story.append(Paragraph(
    "<b>Keywords:</b> acetic acid, RNA denaturation, sunburn, ultraviolet radiation, ribotoxic stress response, "
    "ZAK-alpha, TLR3, damage-associated molecular patterns, vinegar, inflammatory cascade",
    keywords_style
))

# 1. Introduction
story.append(Paragraph("1. Introduction", section_heading))

story.append(Paragraph(
    "Sunburn is among the most common forms of tissue injury experienced by humans worldwide. Despite this "
    "prevalence, the molecular mechanisms underlying the acute inflammatory response to ultraviolet (UV) "
    "radiation have only recently been clarified. For decades, the standard account attributed sunburn "
    "symptoms (erythema, edema, pain, and eventual desquamation) primarily to UV-induced DNA damage and "
    "the resulting activation of the DNA damage response (DDR). While DNA damage remains critically important "
    "for long-term consequences including carcinogenesis, a landmark study published in <i>Molecular Cell</i> "
    "in late 2024 has fundamentally revised our understanding of the acute response.",
    body_first
))

story.append(Paragraph(
    "Vind et al. (2024) demonstrated that the immediate inflammatory and cell death responses to UV "
    "irradiation in skin are driven not by DNA damage but by damage to messenger RNA (mRNA). UV-damaged "
    "mRNA causes ribosome stalling and collision, which activates the kinase ZAK-alpha (MAP3K20), "
    "initiating the ribotoxic stress response (RSR). Downstream, this triggers p38-dependent pyroptotic "
    "cell death and JNK-dependent apoptosis in keratinocytes, along with secretion of inflammatory "
    "cytokines and chemokines. In ZAK-knockout mice, these inflammatory and cell death responses were "
    "absent, confirming ZAK-alpha's central role. The researchers described this as a paradigm shift "
    "requiring revision of existing textbooks.",
    body_style
))

story.append(Paragraph(
    "This finding builds upon earlier work by Bernard et al. (2012), who demonstrated that UV-damaged "
    "noncoding RNA (specifically U1 RNA released from necrotic keratinocytes) acts as a "
    "damage-associated molecular pattern (DAMP), activating Toll-like receptor 3 (TLR3) and its adaptor "
    "TRIF, leading to TNF-alpha and IL-6 production. Together, these studies establish that RNA damage is "
    "both the proximal cause of acute sunburn inflammation (via the RSR) and a key intercellular danger "
    "signal (via DAMP/TLR3 recognition).",
    body_style
))

story.append(Paragraph(
    "In parallel, and entirely independently, dilute vinegar has been used as a folk remedy for sunburn "
    "across cultures and centuries. Anecdotal reports consistently describe rapid relief from pain and "
    "reduction in erythema following topical application. The dermatological literature, however, has "
    "offered only unsatisfying explanations for this efficacy: pH-mediated soothing, vague "
    "\"anti-inflammatory properties,\" or astringent effects. None of these explanations account for the "
    "reported speed of relief or the specificity of acetic acid's action relative to other acids at "
    "comparable pH.",
    body_style
))

story.append(Paragraph(
    "This paper proposes a novel mechanistic link between these two bodies of knowledge.",
    body_style
))

# 2. The Hypothesis
story.append(Paragraph("2. The Hypothesis", section_heading))

story.append(Paragraph(
    "The central hypothesis is as follows: topical application of dilute acetic acid (vinegar) attenuates "
    "the acute UV-induced inflammatory response by denaturing damaged RNA at the site of injury, thereby "
    "disrupting the molecular signals that drive both the ribotoxic stress response and DAMP-mediated "
    "innate immune activation.",
    body_first
))

story.append(Paragraph(
    "This hypothesis rests on three independently established findings that, to the author's knowledge, "
    "have not previously been connected:",
    body_style
))

# Finding 1
story.append(Paragraph("2.1 RNA Damage Drives the Acute Sunburn Response", subsection_heading))

story.append(Paragraph(
    "Vind et al. (2024) demonstrated in both mouse models and human keratinocytes that UVB-induced mRNA "
    "damage activates the ribotoxic stress response through ZAK-alpha. This kinase detects ribosome "
    "collisions caused by damaged mRNA templates and activates downstream MAP kinase cascades (p38, JNK), "
    "resulting in inflammatory cytokine secretion, pyroptotic and apoptotic cell death, immune cell "
    "recruitment, and epidermal thickening. Critically, this response was faster and more acute than "
    "DDR-mediated responses, explaining why sunburn symptoms manifest rapidly after exposure.",
    body_first
))

# Finding 2
story.append(Paragraph("2.2 Damaged RNA Acts as a Danger Signal", subsection_heading))

story.append(Paragraph(
    "Bernard et al. (2012) established that UVB-damaged self-noncoding RNA (U1 RNA) released from "
    "necrotic cells functions as a DAMP, detected by TLR3. This recognition triggers TNF-alpha and IL-6 "
    "production in neighboring, non-irradiated cells, amplifying the inflammatory response beyond the "
    "initially damaged tissue. TLR3-deficient mice showed significantly reduced TNF-alpha upregulation "
    "in the skin following UVB exposure. Additional UV-induced RNA modifications, including 8-oxo-7,8-"
    "dihydroguanosine (8-oxoG), have been identified as DAMPs activating the cGAS-STING pathway, further "
    "broadening the scope of RNA-mediated immune activation following UV injury.",
    body_first
))

# Finding 3
story.append(Paragraph("2.3 Acetic Acid Is a Potent RNA Denaturant", subsection_heading))

story.append(Paragraph(
    "Sumitomo et al. (2009) demonstrated that acetic acid is a strong denaturant for RNA, capable of "
    "cleaving intramolecular hydrogen bonds that maintain RNA secondary and tertiary structure. At a "
    "concentration of 2.0 M, acetic acid exhibited greater denaturing ability than either 2.5 M "
    "formaldehyde or 7.0 M urea, as measured by DNA melting temperature depression. Household vinegar "
    "typically contains 5% acetic acid by volume, corresponding to approximately 0.87 M. While this is "
    "below the 2.0 M concentration used in the Sumitomo study, partial denaturation at lower concentrations "
    "is consistent with the dose-dependent nature of acid-mediated hydrogen bond disruption, and topical "
    "application delivers the acid directly to the site of RNA damage in superficial keratinocytes without "
    "the dilution effects inherent in systemic delivery.",
    body_first
))

# 3. Proposed Mechanism
story.append(Paragraph("3. Proposed Mechanism of Action", section_heading))

story.append(Paragraph(
    "The proposed mechanism integrates the three findings above into a coherent model of vinegar's "
    "action on sunburned skin:",
    body_first
))

story.append(Paragraph(
    "<b>Step 1: UV irradiation damages mRNA in epidermal keratinocytes.</b> UVB radiation induces direct "
    "photochemical modifications to mRNA, including pyrimidine dimers, cross-links, and oxidative "
    "lesions. These modifications cause ribosome stalling during translation.",
    body_style
))

story.append(Paragraph(
    "<b>Step 2: Damaged mRNA triggers the ribotoxic stress response.</b> Ribosome collisions on damaged "
    "mRNA templates activate ZAK-alpha, which phosphorylates downstream MAP2 kinases, leading to p38 "
    "and JNK activation. This produces inflammatory cytokine secretion (IL-1-beta, TNF-alpha, IL-6) "
    "and programmed cell death (pyroptosis via gasdermin pores in humans, apoptosis via JNK).",
    body_style
))

story.append(Paragraph(
    "<b>Step 3: Damaged RNA released from dying cells acts as a DAMP.</b> UV-modified noncoding RNA "
    "(U1 RNA and others) and oxidized guanosine derivatives are released from necrotic keratinocytes. "
    "These are detected by TLR3 (and potentially cGAS) on neighboring cells, amplifying the inflammatory "
    "response through a feed-forward loop.",
    body_style
))

story.append(Paragraph(
    "<b>Step 4: Topical acetic acid denatures damaged RNA.</b> When dilute acetic acid is applied to "
    "sunburned skin, it penetrates the compromised epidermal barrier (which is more permeable due to "
    "UV-induced damage) and contacts damaged RNA in and around injured keratinocytes. The acid cleaves "
    "intramolecular hydrogen bonds, disrupting the secondary structures that are necessary for "
    "recognition by both the ribosomal surveillance machinery (ZAK-alpha detects ribosome collisions, "
    "which require an intact mRNA template being actively translated) and innate immune receptors "
    "(TLR3 recognizes structured, double-stranded RNA motifs).",
    body_style
))

story.append(Paragraph(
    "<b>Step 5: Signal disruption attenuates the inflammatory cascade.</b> By denaturing the RNA "
    "molecules that serve as both the intracellular trigger (RSR) and the extracellular danger signal "
    "(DAMP), acetic acid interrupts the inflammatory cascade at its origin rather than suppressing "
    "downstream symptoms. This accounts for the rapid onset of relief reported by users, as the "
    "intervention targets the cause rather than the consequence of inflammation.",
    body_style
))

# 4. Why pH Alone Cannot Explain It
story.append(Paragraph("4. Why pH Alone Does Not Explain Vinegar's Efficacy", section_heading))

story.append(Paragraph(
    "The prevailing informal explanation for vinegar's effect on sunburn attributes it to pH modulation "
    "or generic acid-mediated effects. This explanation is insufficient for several reasons.",
    body_first
))

story.append(Paragraph(
    "First, if the mechanism were purely pH-dependent, any acid of comparable strength should produce "
    "equivalent results. Citric acid (present in lemon juice at comparable concentrations and similar pH "
    "values) does not produce the same rapid relief anecdotally reported for vinegar. This discrepancy "
    "suggests that the specific chemistry of acetic acid, rather than its proton-donating capacity "
    "alone, is responsible for the observed effect.",
    body_style
))

story.append(Paragraph(
    "Second, the denaturing capacity of carboxylic acids on RNA is not a simple function of pH. "
    "Sumitomo et al. (2009) specifically identified carboxylic acids as a class of strong RNA "
    "denaturants, with acetic acid showing superior denaturing ability relative to other denaturants "
    "at equivalent or even higher concentrations. The mechanism involves direct interaction with RNA "
    "hydrogen bonds, not merely protonation of phosphodiester groups.",
    body_style
))

story.append(Paragraph(
    "Third, the rapid onset of relief is inconsistent with pH-mediated anti-inflammatory effects, "
    "which would require modulation of enzymatic activity or receptor affinity (processes that "
    "operate on timescales of minutes to hours). Direct chemical denaturation of signal molecules, "
    "by contrast, is essentially instantaneous upon contact.",
    body_style
))

# 5. Proposed Experimental Validation
story.append(Paragraph("5. Proposed Experimental Validation", section_heading))

story.append(Paragraph(
    "The hypothesis presented here is readily testable through a series of straightforward experiments. "
    "The following protocol is proposed as a minimal viable experimental design:",
    body_first
))

story.append(Paragraph("5.1 In Vitro Keratinocyte Assay", subsection_heading))

story.append(Paragraph(
    "Primary human keratinocytes or HaCaT cells should be exposed to UVB irradiation at doses "
    "sufficient to induce measurable cytokine production (200-400 mJ/cm<super>2</super>). "
    "Following irradiation, cells should be treated with acetic acid at concentrations corresponding "
    "to diluted household vinegar (0.1-0.87 M). Supernatants should be collected at intervals "
    "(1, 4, 8, 24 hours) and assayed for TNF-alpha, IL-6, IL-1-beta, and IL-8 by ELISA. Cell "
    "viability should be monitored to distinguish anti-inflammatory effects from cytotoxicity.",
    body_first
))

story.append(Paragraph("5.2 pH-Matched Controls", subsection_heading))

story.append(Paragraph(
    "Critically, parallel experiments must be conducted using pH-matched controls with non-carboxylic "
    "acids. Hydrochloric acid and citric acid solutions adjusted to the same pH as the acetic acid "
    "treatment groups should be applied under identical conditions. If the hypothesis is correct, "
    "acetic acid should produce significantly greater attenuation of cytokine production than "
    "pH-matched controls, isolating the RNA-denaturing mechanism from nonspecific acid effects.",
    body_first
))

story.append(Paragraph("5.3 RNA Integrity Assessment", subsection_heading))

story.append(Paragraph(
    "RNA should be extracted from treated and untreated UV-irradiated cells and analyzed by capillary "
    "electrophoresis or gel electrophoresis under denaturing conditions. If acetic acid is acting "
    "through RNA denaturation, treated samples should show greater degradation of RNA secondary "
    "structure compared to pH-matched controls. Specific attention should be paid to U1 RNA and "
    "other noncoding RNA species identified as DAMPs in the Bernard et al. (2012) study.",
    body_first
))

story.append(Paragraph("5.4 ZAK-Alpha Pathway Confirmation", subsection_heading))

story.append(Paragraph(
    "To confirm that the effect operates through the RSR pathway, phosphorylation of p38 and JNK "
    "should be measured by Western blot in UVB-irradiated keratinocytes treated with acetic acid "
    "versus controls. Reduced phosphorylation in acetic acid-treated cells, relative to pH-matched "
    "controls, would support the hypothesis that acetic acid disrupts the RSR by denaturing the "
    "damaged mRNA that triggers ribosome collision and ZAK-alpha activation.",
    body_first
))

story.append(Paragraph("5.5 In Vivo Confirmation", subsection_heading))

story.append(Paragraph(
    "Following positive in vitro results, a simple split-body clinical study should be conducted. "
    "UV-induced erythema on symmetric body sites in human volunteers should be treated with dilute "
    "vinegar on one side and pH-matched citric acid solution on the contralateral side. Erythema "
    "should be quantified by chromameter at intervals over 48 hours. Pain should be assessed by "
    "visual analog scale. This design controls for both placebo effects and pH, directly testing "
    "whether acetic acid's specific chemistry confers additional anti-inflammatory benefit.",
    body_first
))

# 6. Implications
story.append(Paragraph("6. Broader Implications", section_heading))

story.append(Paragraph(
    "If validated, this mechanism has implications beyond sunburn treatment. Any inflammatory condition "
    "in which RNA damage or RNA-mediated DAMP signaling plays a role could potentially be modulated by "
    "topical acetic acid. This includes UV-aggravated inflammatory dermatoses such as lupus "
    "erythematosus, polymorphous light eruption, and photoallergic reactions. The mechanism also "
    "suggests a possible role for acetic acid in attenuating inflammation in other forms of "
    "radiation-induced tissue injury.",
    body_first
))

story.append(Paragraph(
    "More immediately, this hypothesis offers a molecular rationale for a remedy that is effectively "
    "free, universally accessible, and already in widespread informal use. Sunburn affects billions "
    "of people annually. Commercial after-sun products typically rely on aloe vera (a moisturizer "
    "with limited anti-inflammatory evidence), hydrocortisone (a corticosteroid with meaningful side "
    "effects on repeated use), or NSAIDs (which target downstream cyclooxygenase pathways rather than "
    "the initiating signal). If acetic acid acts at the level of the signal itself, it represents a "
    "fundamentally different, and potentially more effective, class of intervention.",
    body_style
))

story.append(Paragraph(
    "It is worth stating plainly: if this mechanism is correct, an effective treatment for one of "
    "the most common forms of acute human discomfort is already available in nearly every household "
    "on earth, at negligible cost. The purpose of this paper is to provide a testable framework so "
    "that this can be confirmed or refuted, and to encourage researchers with access to the necessary "
    "laboratory resources to do so.",
    body_style
))

# 7. Limitations
story.append(Paragraph("7. Limitations and Caveats", section_heading))

story.append(Paragraph(
    "This paper presents a hypothesis, not experimental validation. The proposed mechanism is "
    "consistent with the available evidence but has not been directly tested. Several important "
    "caveats should be noted.",
    body_first
))

story.append(Paragraph(
    "The concentration of acetic acid in household vinegar (approximately 0.87 M) is below the "
    "2.0 M concentration at which Sumitomo et al. (2009) demonstrated robust RNA denaturation. "
    "Whether partial denaturation at lower concentrations is sufficient to meaningfully disrupt "
    "DAMP signaling is an empirical question. However, the topical application context differs "
    "meaningfully from the capillary electrophoresis context of the Sumitomo study: the acid is "
    "delivered directly to damaged tissue with a compromised barrier, potentially achieving locally "
    "effective concentrations.",
    body_style
))

story.append(Paragraph(
    "Acetic acid at concentrations sufficient to denature RNA may also damage viable cells, "
    "potentially exacerbating tissue injury. The therapeutic window, if one exists, must be "
    "empirically defined. Clinical reports suggest that dilute vinegar application to sunburned skin "
    "is generally well tolerated, but application to blistered or severely damaged skin is not "
    "recommended and could cause chemical burns.",
    body_style
))

story.append(Paragraph(
    "The anecdotal evidence for vinegar's efficacy in sunburn, while widespread and persistent across "
    "cultures, has not been subjected to rigorous controlled study. It is possible that the reported "
    "benefits are attributable to placebo effect, evaporative cooling, or other confounds. This paper "
    "does not claim that vinegar works; it proposes a specific mechanism by which it <i>could</i> work, "
    "and provides a framework for testing that mechanism.",
    body_style
))

# 8. Conclusion
story.append(Paragraph("8. Conclusion", section_heading))

story.append(Paragraph(
    "The discovery that RNA damage (not DNA damage) drives the acute sunburn inflammatory "
    "response represents a paradigm shift in our understanding of UV-induced tissue injury. This "
    "paper proposes that vinegar's long-observed efficacy as a sunburn remedy may be explained by "
    "acetic acid's independently documented capacity to denature RNA, thereby disrupting the damaged "
    "RNA molecules that serve as both intracellular triggers and extracellular danger signals in the "
    "sunburn inflammatory cascade.",
    body_first
))

story.append(Paragraph(
    "The hypothesis is testable, the experiments are straightforward, and the implications are "
    "significant. Should validation confirm the proposed mechanism, it would not only explain a "
    "centuries-old folk remedy but would also identify a novel point of intervention in RNA-mediated "
    "inflammatory signaling with potential applications beyond dermatology.",
    body_style
))

story.append(Paragraph(
    "In the meantime, vinegar remains inexpensive, widely available, and, when properly "
    "diluted, safe for topical use on mild sunburn. Sometimes the simplest interventions are the "
    "ones we overlook because we lack the framework to understand them. Now we may have that framework.",
    body_style
))

# Conflicts of Interest
story.append(Paragraph("Conflicts of Interest", section_heading))
story.append(Paragraph(
    "The author has no financial conflicts of interest to declare and no affiliation with any "
    "vinegar manufacturer. This work was not funded by any grant or institution.",
    body_first
))

# References
story.append(Paragraph("References", section_heading))

refs = [
    "1. Vind AC, Wu Z, Firdaus MJ, et al. The ribotoxic stress response drives acute inflammation, "
    "cell death, and epidermal thickening in UV-irradiated skin in vivo. <i>Molecular Cell</i>. "
    "2024;84(24):4774-4789.e9. doi:10.1016/j.molcel.2024.10.044",

    "2. Bernard JJ, Cowing-Zitron C, Nakatsuji T, et al. Ultraviolet radiation damages self noncoding "
    "RNA and is detected by TLR3. <i>Nature Medicine</i>. 2012;18(8):1286-1290. doi:10.1038/nm.2861",

    "3. Sumitomo K, Yamaguchi Y, Yoshida S. Acetic acid denaturing for RNA capillary polymer "
    "electrophoresis. <i>Electrophoresis</i>. 2009;30(10):1835-1841. doi:10.1002/elps.200800457",

    "4. Elhage KG, St. Surin-Lord S, Grunseich K, et al. Acetic acid and the skin: a review of "
    "vinegar in dermatology. <i>International Journal of Dermatology</i>. 2022;61(7):804-811. "
    "doi:10.1111/ijd.15804",

    "5. Ahmad I, Simanyi E, Engasser P, et al. Toll-like receptor-4 deficiency enhances repair of "
    "UVR-induced cutaneous DNA damage by nucleotide excision repair mechanism. <i>Journal of "
    "Investigative Dermatology</i>. 2014;134(6):1710-1717. doi:10.1038/jid.2013.530",

    "6. Gehrke N, Mertens C, Zillinger T, et al. Oxidative damage of DNA confers resistance to "
    "cytosolic nuclease TREX1 degradation and potentiates STING-dependent immune sensing. "
    "<i>Immunity</i>. 2013;39(3):482-495. doi:10.1016/j.immuni.2013.08.004",

    "7. Li Z, Dou X, Ni Y, Sumitomo K, Yamaguchi Y. Acetic acid denaturing pulsed field capillary "
    "electrophoresis for RNA separation. <i>Electrophoresis</i>. 2010;31(21):3531-3536. "
    "doi:10.1002/elps.201000175",

    "8. Borkar AN, Rout MK, Hosur RV. Denaturation of HIV-1 protease (PR) monomer by acetic acid: "
    "mechanistic and trajectory insights from molecular dynamics simulations and NMR. <i>Proteins</i>. "
    "2012;80(6):1413-1424. doi:10.1002/prot.24038",

    "9. Borkar AN, Rout MK, Hosur RV. Visualization of early events in acetic acid denaturation of "
    "HIV-1 protease: a molecular dynamics study. <i>PLoS One</i>. 2011;6(6):e19830. "
    "doi:10.1371/journal.pone.0019830",

    "10. Weeks KM, Mauger DM. Exploring RNA structural codes with SHAPE chemistry. "
    "<i>Accounts of Chemical Research</i>. 2011;44(12):1280-1291. doi:10.1021/ar200051h",
]

for ref in refs:
    story.append(Paragraph(ref, ref_style))

# Final note
story.append(Spacer(1, 24))
story.append(HRFlowable(width="40%", thickness=0.5, color=HexColor('#CCCCCC')))
story.append(Spacer(1, 8))
story.append(Paragraph(
    "This preprint is released under CC BY 4.0. The author encourages reproduction, "
    "testing, and citation without restriction.",
    ParagraphStyle(
        'FinalNote',
        parent=body_style,
        fontSize=8.5,
        fontName='Times-Italic',
        alignment=TA_CENTER,
        firstLineIndent=0,
        textColor=HexColor('#666666')
    )
))

# Build
doc.build(story)
print("PDF generated successfully.")