import ROOT

features = [
    'B_LOG_OWNPV_DIRA',
    'B_LOG_MIPCHI2DV',
    'B_LOG_OWNPVVDRHO', 
    'B_LOG_OWNPV_CHI2NDOF',
    'B_DTF_MASS_PV_CTAUERR',
    'B_LOG_DTF_MASS_PV_CHI2DOF',
    'B_DOCA23',
    'D_LOG_DIRA_ORIVX',
    'D_LOG_MIPCHI2DV', 
    'D_LOG_OWNPVVDRHO', 
    'D_LOG_OWNPV_CHI2NDOF',
    'MIN_H_PT', 
    'MIN_H_LOG_IPCHI2',
    'MAX_H_PROBNN_GHOST',
    'KS0_LOG_OWNPVVDRHO',
    'KS0_LOG_DTF_MASS_PV_CHI2DOF',
    'KS0_PT',
    'KS0_ETA',
    'MIN_Pi_KS0_PT',
]

needed_cols = [
    "EVENTNUMBER",
    "B_KS0_FD_ORIVX",
    "KS0_P",
    "KS0_OWNPV_IPCHI2",
    "Pi_1_KS0_PROBNN_GHOST",
    "Pi_2_KS0_PROBNN_GHOST",
    "Pi_1_KS0_TRACK_UTHITADCS",
    "Pi_2_KS0_TRACK_UTHITADCS",
    "Pi_1_KS0_TRACK_NUTHITS",
    "Pi_1_KS0_TRACK_NFTHITS",
    "Pi_2_KS0_TRACK_NUTHITS",
    "Pi_2_KS0_TRACK_NFTHITS",
    "B_M",
    "B_M_K0Pi",
    "B_OWNPV_FD",
    "B_P",
    "Pi_1_KS0_OWNPV_IPCHI2",
    "Pi_2_KS0_OWNPV_IPCHI2",
    "Pi_Bachelor_OWNPV_IPCHI2",
    "H1_OWNPV_IPCHI2",
    "H2_OWNPV_IPCHI2",
    "H3_OWNPV_IPCHI2",
    "H1_PROBNN_K",
    "H1_PROBNN_PI",
    "H2_PROBNN_K",
    "H2_PROBNN_PI",
    "H3_PROBNN_K",
    "H3_PROBNN_PI",
    "Pi_Bachelor_PROBNN_K",
    "Pi_Bachelor_PROBNN_PI",
    "B_OWNPV_DIRA",
    "B_MIPCHI2DV",
    "B_OWNPVVDRHO",
    "B_OWNPV_CHI2NDOF",
    "B_DTF_MASS_PV_CHI2DOF",
    "B_D_DIRA_ORIVX",
    "D_MIPCHI2DV",
    "D_OWNPVVDRHO",
    "D_OWNPV_CHI2NDOF",
    "D_M",
    "H1_PT",
    "H2_PT",
    "H3_PT",
    "H1_PROBNN_GHOST",
    "H2_PROBNN_GHOST",
    "H3_PROBNN_GHOST",
    "KS0_OWNPVVDRHO",
    "KS0_DTF_MASS_PV_CHI2DOF",
    "KS0_PZ",
    "KS0_PT",
    "KS0_M",
    "Pi_1_KS0_PT",
    "Pi_2_KS0_PT",
    "H1_PPHASRICH",
    "H2_PPHASRICH",
    "H3_PPHASRICH",
    "Pi_Bachelor_PPHASRICH",
    "Pi_1_KS0_PPHASRICH",
    "Pi_2_KS0_PPHASRICH",
]

def add_columns(rdf):
    
    rdf = rdf.Define("KS0_LTIME_ORIVX", "KS0_M*B_KS0_FD_ORIVX/KS0_P/0.3") ## in ps
    rdf = rdf.Define("LOG_KS0_OWNPV_IPCHI2", "log(KS0_OWNPV_IPCHI2)")
    rdf = rdf.Define("MAX_Pi_KS0_PROBNN_GHOST", "max(Pi_1_KS0_PROBNN_GHOST, Pi_2_KS0_PROBNN_GHOST)")
    rdf = rdf.Define("MIN_Pi_KS0_PROBNN_GHOST", "min(Pi_1_KS0_PROBNN_GHOST, Pi_2_KS0_PROBNN_GHOST)")
    rdf = rdf.Define("Pi_1_KS0_SUM_TRACK_UTHITADCS", "std::accumulate(Pi_1_KS0_TRACK_UTHITADCS.begin(), Pi_1_KS0_TRACK_UTHITADCS.end(), 0.)")
    rdf = rdf.Define("Pi_1_KS0_MIN_TRACK_UTHITADCS", "*std::min_element(Pi_1_KS0_TRACK_UTHITADCS.begin(), Pi_1_KS0_TRACK_UTHITADCS.end())")
    rdf = rdf.Define("Pi_2_KS0_SUM_TRACK_UTHITADCS", "std::accumulate(Pi_2_KS0_TRACK_UTHITADCS.begin(), Pi_2_KS0_TRACK_UTHITADCS.end(), 0.)")
    rdf = rdf.Define("Pi_2_KS0_MIN_TRACK_UTHITADCS", "*std::min_element(Pi_2_KS0_TRACK_UTHITADCS.begin(), Pi_2_KS0_TRACK_UTHITADCS.end())")
    rdf = rdf.Define("KS0_MIN_TRACK_UTHITADCS", "min(Pi_1_KS0_MIN_TRACK_UTHITADCS, Pi_2_KS0_MIN_TRACK_UTHITADCS)")
    rdf = rdf.Define("KS0_MIN_SUM_TRACK_UTHITADCS", "min(Pi_1_KS0_SUM_TRACK_UTHITADCS, Pi_2_KS0_SUM_TRACK_UTHITADCS)")
    rdf = rdf.Define("KS0_SUM_TRACK_UTHITADCS", "Pi_1_KS0_SUM_TRACK_UTHITADCS + Pi_2_KS0_SUM_TRACK_UTHITADCS")
    rdf = rdf.Define("KS0_SUM_TRACK_NUTHITS", "Pi_1_KS0_TRACK_NUTHITS + Pi_2_KS0_TRACK_NUTHITS")
    rdf = rdf.Define("KS0_SUM_TRACK_NFTHITS", "Pi_1_KS0_TRACK_NFTHITS + Pi_2_KS0_TRACK_NFTHITS")



    rdf = rdf.Define("B_OWNPV_LTIME", "B_M*B_OWNPV_FD/B_P/0.3") ## in ps
    rdf = rdf.Define("MIN_KS0_DAUGHTER_LOG_IPCHI2", "min(log(Pi_1_KS0_OWNPV_IPCHI2), log(Pi_2_KS0_OWNPV_IPCHI2))")
    rdf = rdf.Define("MIN_3_PIONS_LOG_IPCHI2", "min(MIN_KS0_DAUGHTER_LOG_IPCHI2, log(Pi_Bachelor_OWNPV_IPCHI2))")
    rdf = rdf.Define("MIN_H_LOG_IPCHI2", "min(min(log(H1_OWNPV_IPCHI2), log(H2_OWNPV_IPCHI2)), log(H3_OWNPV_IPCHI2))")
    rdf = rdf.Define("MIN_LOG_IPCHI2", "min(MIN_H_LOG_IPCHI2,MIN_3_PIONS_LOG_IPCHI2)")



    # -----------------------------
    # Custom PID definitions
    # -----------------------------
    rdf = rdf.Define("H1_PIDK_CUSTOM",  "H1_PROBNN_K  * (1 - H1_PROBNN_PI)")
    rdf = rdf.Define("H1_PIDPI_CUSTOM", "H1_PROBNN_PI * (1 - H1_PROBNN_K)")

    rdf = rdf.Define("H2_PIDK_CUSTOM",  "H2_PROBNN_K  * (1 - H2_PROBNN_PI)")
    rdf = rdf.Define("H2_PIDPI_CUSTOM", "H2_PROBNN_PI * (1 - H2_PROBNN_K)")

    rdf = rdf.Define("H3_PIDK_CUSTOM",  "H3_PROBNN_K  * (1 - H3_PROBNN_PI)")
    rdf = rdf.Define("H3_PIDPI_CUSTOM", "H3_PROBNN_PI * (1 - H3_PROBNN_K)")

    rdf = rdf.Define(
        "Pi_Bachelor_PIDK_CUSTOM",
        "Pi_Bachelor_PROBNN_K * (1 - Pi_Bachelor_PROBNN_PI)"
    )
    rdf = rdf.Define(
        "Pi_Bachelor_PIDPI_CUSTOM",
        "Pi_Bachelor_PROBNN_PI * (1 - Pi_Bachelor_PROBNN_K)"
    )

    # -----------------------------
    # PDG-based PID selection
    # -----------------------------
    rdf = rdf.Define(
        "H1_PID_CUSTOM",
        "(abs(H1_PARTICLE_ID) == 321 ? H1_PIDK_CUSTOM : "
        " abs(H1_PARTICLE_ID) == 211 ? H1_PIDPI_CUSTOM : -999.)"
    )

    rdf = rdf.Define(
        "H2_PID_CUSTOM",
        "(abs(H2_PARTICLE_ID) == 321 ? H2_PIDK_CUSTOM : "
        " abs(H2_PARTICLE_ID) == 211 ? H2_PIDPI_CUSTOM : -999.)"
    )

    rdf = rdf.Define(
        "H3_PID_CUSTOM",
        "(abs(H3_PARTICLE_ID) == 321 ? H3_PIDK_CUSTOM : "
        " abs(H3_PARTICLE_ID) == 211 ? H3_PIDPI_CUSTOM : -999.)"
    )

    rdf = rdf.Define(
        "Pi_Bachelor_PID_CUSTOM",
        "(abs(Pi_Bachelor_PARTICLE_ID) == 321 ? Pi_Bachelor_PIDK_CUSTOM : "
        " abs(Pi_Bachelor_PARTICLE_ID) == 211 ? Pi_Bachelor_PIDPI_CUSTOM : -999.)"
    )
    
    rdf = rdf.Define("B_LOG_OWNPV_DIRA", "log(B_OWNPV_DIRA)")
    rdf = rdf.Define("B_LOG_MIPCHI2DV", "log(B_MIPCHI2DV)")
    rdf = rdf.Define("B_LOG_OWNPVVDRHO", "log(B_OWNPVVDRHO)")
    rdf = rdf.Define("B_LOG_OWNPV_CHI2NDOF", "log(B_OWNPV_CHI2NDOF)")
    rdf = rdf.Define("B_LOG_DTF_MASS_PV_CHI2DOF", "log(B_DTF_MASS_PV_CHI2DOF)")


    rdf = rdf.Define("D_LOG_DIRA_ORIVX", "log(B_D_DIRA_ORIVX)")
    rdf = rdf.Define("D_LOG_MIPCHI2DV", "log(D_MIPCHI2DV)")
    rdf = rdf.Define("D_LOG_OWNPVVDRHO", "log(D_OWNPVVDRHO)")
    rdf = rdf.Define("D_LOG_OWNPV_CHI2NDOF", "log(D_OWNPV_CHI2NDOF)")

    rdf = rdf.Define("MIN_H_PT", "min(min(H1_PT, H2_PT), H3_PT)")
    rdf = rdf.Define("MAX_H_PROBNN_GHOST", "max(max(H1_PROBNN_GHOST, H2_PROBNN_GHOST), H3_PROBNN_GHOST)")

    rdf = rdf.Define("KS0_LOG_OWNPVVDRHO", "log(KS0_OWNPVVDRHO)")
    rdf = rdf.Define("KS0_LOG_DTF_MASS_PV_CHI2DOF", "log(KS0_DTF_MASS_PV_CHI2DOF)")
    rdf = rdf.Define("KS0_ETA", "asinh(KS0_PZ/KS0_PT)")
    rdf = rdf.Define("MIN_Pi_KS0_PT", "min(Pi_1_KS0_PT, Pi_2_KS0_PT)")
    
    return rdf

def define_constants(channel):

    if channel == "BdToDmKstarp":
        event_type = "11166125"
        d_daughters = "Kpipi"
        B_PDG_ID = 511
        D_PDG_ID = 411
        H1_PDG_ID = 321
        H2_PDG_ID = 211
        H3_PDG_ID = 211
        B_MASS = 5279.63
        D_MASS = 1869.5

    elif channel == "BsToDsmKstarp":
        event_type = "13166191"
        d_daughters = "KKpi"
        B_PDG_ID = 531
        D_PDG_ID = 431
        H1_PDG_ID = 321
        H2_PDG_ID = 321
        H3_PDG_ID = 211
        B_MASS = 5366.91
        D_MASS = 1968.35
    else:
        raise ValueError("Invalid channel")

    return {
        "event_type": event_type,
        "d_daughters": d_daughters,
        "B_PDG_ID": B_PDG_ID,
        "D_PDG_ID": D_PDG_ID,
        "H1_PDG_ID": H1_PDG_ID,
        "H2_PDG_ID": H2_PDG_ID,
        "H3_PDG_ID": H3_PDG_ID,
        "B_MASS": B_MASS,
        "D_MASS": D_MASS,
        "KSTAR_PDG_ID": 323,
        "KS0_PDG_ID": 310,
        "PI_PDG_ID": 211,
        "K_PDG_ID": 321,
        "KS0_MASS": 497.611,
        "KSTAR_MASS": 891.67
    }

# def preselection(sig_rdf, bkg_rdf):
