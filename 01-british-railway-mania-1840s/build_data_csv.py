import csv
import os as _os
OUT = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "data.csv")
U="GBP million nominal"
BOT=("Board of Trade Railway Department, Report for 1858 (Galton), pp. v-ix","https://www.ekeving.se/ext/uk/Report_1858/0-XX.pdf")
LAR=("D. Lardner, Railway Economy (1850), ch. IV pp. 56-57 and ch. XIII, citing parliamentary returns","https://archive.org/details/railwayeconomytr00larduoft")
OD1=("Odlyzko, Collective hallucinations and inefficient markets (2010), Table 1, from Mitchell, British Historical Statistics (1988)","https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf")
OD2=("Odlyzko, Collective hallucinations and inefficient markets (2010), Table 2, mostly from Mitchell, British Historical Statistics (1988)","https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf")
ODT=("Odlyzko, Collective hallucinations and inefficient markets (2010), text and endnotes","https://www-users.cse.umn.edu/~odlyzko/doc/hallucinations.pdf")
OD18=("Odlyzko, The railway mania of the 1860s and financial innovation (2024), Table 2, from official returns","https://www-users.cse.umn.edu/~odlyzko/doc/mania18.pdf")
C10=("G. Campbell, Bubbles and Leverage (2010), MPRA Paper 29839","https://mpra.ub.uni-muenchen.de/29839/1/MPRA_paper_29839.pdf")
C14=("G. Campbell, Government Policy during the British Railway Mania and the 1847 Commercial Crisis (2014)","https://pureadmin.qub.ac.uk/ws/files/18161511/RailwayCrisis.pdf")
# range specs: (low fraction, high fraction, basis)
R_GDP=(-.10,.10,"judgement: national income reconstructed by scholars a century later from fragmentary data; alternative modern GDP series differ by several percent")
R_CAPEX=(-.15,.15,"judgement: Mitchell's reconstruction from company accounts; includes/excludes land and parliamentary costs depending on definition; Campbell-cited Mitchell (1964) ratios imply a ~10% different capex/GDP")
R_TOTINV=(-.20,.20,"judgement: economy-wide capital formation estimate reconstructed decades later; weakest series in the table")
R_PCTGDP=(-.22,.25,"judgement: compounds capex (+/-15%) and GDP (+/-10%) uncertainty; Odlyzko-table ratio vs Campbell/Mitchell-1964 ratio differ by ~0.5 pt")
R_MILES=(-.05,.05,"source spread: Mitchell (via Odlyzko 2010) vs Tooke-Newmarch (via Odlyzko 'Railway Mania' paper) vs Board of Trade mid-year counts differ by up to ~5%")
R_MCAP=(-.04,.03,"source spread: Mitchell series vs Lardner/Board of Trade primary returns (agree within 0.3% for 1847; Mitchell is 2% above primary in 1848-53)")
R_MFLOW=(-.15,.15,"judgement: difference of two stock figures each good to ~3%; early returns incomplete")
R_MREV=(-.03,.05,"source spread: Mitchell series vs Lardner (1843-48, within 2%) and Board of Trade (1849+, 3-5% higher)")
R_LREV=(-.02,.04,"judgement: exact reported returns but some small companies did not report, so slight understatement likely; Mitchell rounding differs by up to 1.5%")
R_LEQ=(-.03,.03,"judgement: exact reported return; residual error from non-reporting companies and shares issued at discount/premium (book vs cash)")
R_LDEBT=(-.03,.10,"judgement: exact reported return, but excludes temporary bank advances, directors' personal guarantees and other unofficial borrowing, so understatement is likelier than overstatement")
R_LTOT=(-.03,.04,"judgement: exact reported return; agrees with Mitchell series within 0.3% for 1847; small upside for unreported borrowing")
R_BEQ=(-.03,.03,"judgement: exact Board of Trade statistic; residual error from non-reporting small companies and book vs cash (discounted share issues)")
R_BDEBT=(-.03,.10,"judgement: exact Board of Trade statistic for statutory loans/debentures; excludes unofficial borrowing (temporary bank loans, later Lloyd's bonds), so true debt was probably higher")
R_BTOT=(-.02,.04,"source spread: Board of Trade primary vs Mitchell series (Mitchell ~2% higher 1849-53, identical 1854-55)")
R_BFLOW=(-.10,.10,"judgement: Board of Trade reported flow; differs from change in reported stock by up to ~3% (1854), plus coverage gaps")
R_DFLOW=(-.25,.25,"judgement: derived as change in year-end stocks, so small stock errors and reclassifications (e.g. 1849-50 ordinary/preference) are magnified")
R_BREV=(-.05,.02,"source spread: Board of Trade UK figure vs Mitchell series (3-5% lower, possibly narrower coverage)")
R_NET=(-.12,.12,"judgement: Board of Trade estimated working expenses from an average of only those companies that furnished statements, so net receipts are softer than gross")
R_INT=(-.05,.05,"judgement: reported amount but computed by Board of Trade from average rates on reported capital")
R_RATE=(-.12,.12,"judgement: inherits the uncertainty of estimated working expenses / net receipts")
R_RATIO=(-.08,.15,"judgement: combines numerator and denominator ranges; debt likelier understated and revenue possibly overstated vs Mitchell, so skew is upward")
R_RATIO_T=(-.05,.08,"judgement: combines total-capital (-2/+4%) and revenue (-5/+2%) ranges")
R_AUTH=(-.01,.01,"judgement: exact tally of statutory powers in Acts; tight range covers only transcription/OCR and minor return discrepancies")
R_AUTHQ=(-.04,.04,"source spread: official returns for the same session disagree slightly (e.g. 4,538 vs 4,593 miles for 1846; 2,695 vs 2,700 for 1845)")
R_SPACK=(-.10,.10,"judgement: private newspaper compilation (Spackman, The Times) of company-announced capital, not an audited return")
R_CAMP=(-.10,.10,"judgement: built from weekly Railway Times lists covering London-listed companies only; provincial-only listings omitted")
R_EXACT=(0,0,"judgement: exact count from official return; no meaningful error")
rows=[]
def add(y,m,v,unit,fs,scope,src,q,r,lohi=None):
    if lohi: lo,hi=lohi
    else:
        a,b=v*(1+r[0]),v*(1+r[1]); lo,hi=min(a,b),max(a,b)
    nd=0 if unit in("miles","count") else 3 if unit==U else 2
    f=lambda x: int(round(x)) if nd==0 else round(x,nd)
    rows.append([y,m,v,f(lo),f(hi),r[2],unit,fs,scope,src[0],src[1],q])

gdp={1840:510,1841:481,1842:459,1843:459,1844:506,1845:537,1846:580,1847:604,1848:580,1849:588,1850:534,1851:565,1852:572,1853:646,1854:686,1855:707}
inv={1840:9.7,1841:6.5,1842:5.4,1843:4.8,1844:5.0,1845:13.1,1846:30.0,1847:43.9,1848:33.1,1849:24.8,1850:13.1,1851:9.9,1852:9.7,1853:10.2,1854:12.7,1855:11.3}
tot={1840:55,1841:35,1842:31,1843:27,1844:30,1845:46,1846:69,1847:88,1848:71,1849:60,1850:47,1851:46,1852:53,1853:59,1854:64,1855:62}
for y in gdp:
    add(y,"nominal_gdp",gdp[y],U,"flow","UK GDP at factor cost, current prices",OD1,"scholar estimate (via Mitchell) as tabulated by Odlyzko",R_GDP)
    add(y,"capex",inv[y],U,"flow","UK railway investment (gross capital formation by railways)",OD1,"scholar estimate (Mitchell) as tabulated by Odlyzko",R_CAPEX)
    add(y,"other",tot[y],U,"flow","UK total (economy-wide) investment, for scale",OD1,"scholar estimate as tabulated by Odlyzko",R_TOTINV)
    add(y,"other",round(100*inv[y]/gdp[y],2),"percent","flow","railway investment as % of GDP",OD1,"derived: capex / nominal_gdp, both from Odlyzko Table 1",R_PCTGDP)
for y,v in {1846:5.7,1847:6.7,1848:4.7}.items():
    add(y,"other",v,"percent","flow","railway investment as % of GDP, alternative estimate (Mitchell 1964 as cited by Campbell)",C10,"scholar estimate; differs from Odlyzko-table ratio because of a different GDP denominator",R_PCTGDP)

miles={1840:1498,1841:1775,1842:1939,1843:2044,1844:2148,1845:2441,1846:3036,1847:3945,1848:5345,1849:6032,1850:6621,1851:6890,1852:7336,1853:7639,1854:8054,1855:8280}
cap={1840:48.1,1841:55.3,1842:62.4,1843:67.5,1844:77.5,1845:88.5,1846:126.3,1847:167.3,1848:204.4,1849:234.4,1850:245.8,1851:253.0,1852:268.7,1853:278.4,1854:286.1,1855:297.6}
rev={1843:(3.1,1.4,4.5),1844:(3.4,1.6,5.0),1845:(3.9,2.2,6.1),1846:(4.6,2.8,7.5),1847:(5.0,3.3,8.4),1848:(5.6,4.2,9.8),1849:(6.0,5.4,11.4),1850:(6.5,6.2,12.7),1851:(7.6,6.9,14.4),1852:(7.3,7.7,15.0),1853:(8.0,9.2,17.2),1854:(9.6,9.7,19.3),1855:(10.0,10.5,20.5)}
prev=None
for y in sorted(miles):
    add(y,"other",miles[y],"miles","stock","miles of railway open",OD2,"scholar compilation (Mitchell) as tabulated by Odlyzko",R_MILES)
    add(y,"total_capital_outstanding",cap[y],U,"stock","cumulative paid-up capital (shares + loans), Mitchell series; 1848-53 runs GBP 4-5m above the Lardner/Board of Trade primary series",OD2,"scholar compilation (Mitchell) as tabulated by Odlyzko; no debt/equity split",R_MCAP)
    if prev is not None and y<=1847:
        add(y,"total_capital_raised",round(cap[y]-prev,1),U,"flow","capital raised in year, shares + loans (Mitchell series)",OD2,"derived: year-on-year change in Mitchell paid-up capital stock",R_MFLOW)
    prev=cap[y]
for y,(p,g,t) in rev.items():
    sc="gross traffic receipts, Mitchell series; 1843-48 values correspond to returns for years ending 30 June; 1849+ runs GBP 0.4-1.0m below Board of Trade UK figure"
    add(y,"revenue",t,U,"flow",sc,OD2,"scholar compilation (Mitchell) as tabulated by Odlyzko",R_MREV)
    add(y,"other",p,U,"flow","passenger receipts (Mitchell series)",OD2,"scholar compilation (Mitchell) as tabulated by Odlyzko",R_MREV)
    add(y,"other",g,U,"flow","goods receipts (Mitchell series)",OD2,"scholar compilation (Mitchell) as tabulated by Odlyzko",R_MREV)

lr={1843:(3.110257,1.424932,4.535189),1844:(3.439294,1.635380,5.074674),1845:(3.976341,2.233373,6.209714),1846:(4.725216,2.840354,7.565569),1847:(5.148002,3.362884,8.510886),1848:(5.702382,4.213170,9.933552)}
PL="primary (parliamentary returns reproduced by Lardner)"
for y,(p,g,t) in lr.items():
    add(y,"revenue",round(t,3),U,"flow","UK gross traffic receipts, 12 months ending 30 June of year shown",LAR,PL,R_LREV)
    add(y,"other",round(p,3),U,"flow","passenger receipts, 12 months ending 30 June",LAR,PL,R_LREV)
    add(y,"other",round(g,3),U,"flow","goods, cattle, parcels, mails receipts, 12 months ending 30 June",LAR,PL,R_LREV)
add(1848,"other",5.745,U,"flow","gross traffic receipts, HALF-YEAR 1 July - 31 Dec 1848 only",LAR,PL+"; six months, do not treat as annual",R_LREV)

add(1847,"equity_outstanding",126.149,U,"stock","capital paid up by shareholders to 1 Jan 1848 (ordinary + preference)",LAR,PL,R_LEQ)
add(1847,"debt_outstanding",40.789,U,"stock","paid by lenders on debentures and other securities to 1 Jan 1848",LAR,PL,R_LDEBT)
add(1847,"total_capital_outstanding",166.938,U,"stock","shares + loans paid up to 1 Jan 1848",LAR,PL,R_LTOT)
add(1848,"equity_raised",30.359,U,"flow","paid up in shares during 1848",LAR,PL,R_BFLOW)
add(1848,"debt_raised",2.876,U,"flow","paid up in loans during 1848 (net figure; gross new borrowing unknown)",LAR,PL,R_DFLOW)
add(1848,"total_capital_raised",33.235,U,"flow","shares + loans raised during 1848",LAR,"derived: 30.359 + 2.876; matches 200.173 - 166.938",R_BFLOW)
add(1848,"equity_outstanding",156.509,U,"stock","share capital paid up to 1 Jan 1849",LAR,"derived: 126.149 + 30.359",R_LEQ)
add(1848,"debt_outstanding",43.664,U,"stock","loans and debentures to 1 Jan 1849",LAR,"derived: 40.789 + 2.876",R_LDEBT)
add(1848,"total_capital_outstanding",200.173,U,"stock","shares + loans raised to 1 Jan 1849",LAR,PL,R_LTOT)
add(1848,"other",143.718,U,"stock","unexercised powers: capital companies were still authorised to raise by shares and loan at 1 Jan 1849",LAR,PL,R_AUTHQ)

bot={
1849:(158.560118,19.852506,178.412624,51.335154,229.747778,3.519366,11.806498,2.974208,1.88,2.83),
1850:(150.022877,34.740800,184.763677,55.507068,240.270745,4.509309,13.204668,2.753259,1.83,3.02),
1851:(155.060024,34.494155,189.554179,58.686717,248.240896,4.459703,14.997459,3.788900,2.44,3.32),
1852:(161.400256,38.700755,200.101011,64.064668,264.165672,4.763523,15.710554,3.887282,2.40,3.27),
1853:(165.054677,43.527379,208.582056,64.742458,273.324514,4.873589,18.035879,5.046145,3.05,3.63),
1854:(166.030806,49.377952,215.408758,70.660036,286.068794,5.496474,20.215724,5.622175,3.39,3.88),
1855:(169.604017,52.818026,222.422043,75.161241,297.583284,5.888857,21.507599,5.295095,3.12,3.76),
1856:(174.359304,57.057171,231.416475,77.359419,308.775894,6.334850,23.165493,5.942862,3.40,3.97),
1857:(178.624394,58.120627,236.751021,78.406237,315.157258,6.374456,24.174610,6.438088,3.60,4.06),
1858:(181.837781,61.854547,243.692328,81.683179,325.375507,6.653166,23.956749,5.564776,3.06,3.75)}
raised={1849:29.574719,1850:10.522967,1851:7.970151,1852:15.924783,1853:9.158835,1854:12.452374,1855:11.514490,1856:11.192610,1857:6.381364,1858:10.218249}
pe,pd=156.509,43.664
P="primary (Board of Trade return)"
summ=[]
for y in sorted(bot):
    o,pf,sh,ln,t,ip,gr,av,dr,npct=bot[y]
    add(y,"equity_outstanding",round(sh,3),U,"stock","UK ordinary + preference share capital paid up at 31 Dec",BOT,P,R_BEQ)
    add(y,"debt_outstanding",round(ln,3),U,"stock","UK railway loans and debentures raised, at 31 Dec",BOT,P,R_BDEBT)
    add(y,"total_capital_outstanding",round(t,3),U,"stock","UK total raised by shares and loans to 31 Dec",BOT,P,R_BTOT)
    add(y,"other",round(o,3),U,"stock","ordinary share capital paid up at 31 Dec"+(" (1849 ordinary/preference split is inconsistent with 1850; reclassification likely)" if y==1849 else ""),BOT,P,(-.08,.08,"judgement: 1849 vs 1850 ordinary/preference classification changed, so the split is uncertain") if y==1849 else R_BEQ)
    add(y,"other",round(pf,3),U,"stock","preference share capital paid up at 31 Dec (fixed-charge quasi-debt)",BOT,P,(-.05,.75,"judgement: 1849 figure probably understates preference capital; 1850 return shows 34.7 after reclassification") if y==1849 else (-.05,.05,"judgement: exact Board of Trade statistic; classification of guaranteed/preference stock varied between companies"))
    add(y,"other",round(ln+pf,3),U,"stock","loans + preference capital (all prior-charge capital) at 31 Dec",BOT,"derived: loans + preference",(-.04,.20,"judgement: 1849 preference likely understated") if y==1849 else (-.04,.08,"judgement: combines loan (-3/+10%) and preference (+/-5%) ranges"))
    add(y,"total_capital_raised",round(raised[y],3),U,"flow","UK money raised by shares and loans during year",BOT,P,R_BFLOW)
    add(y,"debt_raised",round(ln-pd,3),U,"flow","net increase in loans/debentures during year (net of repayments; gross issuance unknown)",BOT,"derived: change in year-end loan stock"+(" (1848 stock from Lardner)" if y==1849 else ""),R_DFLOW)
    add(y,"equity_raised",round(sh-pe,3),U,"flow","net increase in ordinary + preference share capital during year",BOT,"derived: change in year-end share-capital stock"+(" (1848 stock from Lardner)" if y==1849 else ""),R_MFLOW)
    add(y,"revenue",round(gr,3),U,"flow","UK gross receipts, calendar year",BOT,P,R_BREV)
    add(y,"net_income_or_dividends",round(ip+av,3),U,"flow","net receipts (gross receipts less working expenses) before interest and preference dividends",BOT,"derived: interest on preference+loans plus amount available for ordinary dividend",R_NET)
    add(y,"net_income_or_dividends",round(av,3),U,"flow","amount available for ordinary dividend after working expenses, loan interest and preference dividends",BOT,P+"; working expenses estimated by Board of Trade",(-.25,.25,"judgement: residual after subtracting estimated working expenses and fixed charges, so errors in net receipts roughly double"))
    add(y,"other",round(ip,3),U,"flow","interest on loans plus preference dividends",BOT,P,R_INT)
    add(y,"other",dr,"percent","flow","average dividend rate on ordinary share capital",BOT,P,(-.25,.25,"judgement: residual-based; see amount available for ordinary dividend"))
    add(y,"other",npct,"percent","flow","net receipts as % of total capital and loans",BOT,P,R_RATE)
    add(y,"other",round(100*gr/t,2),"percent","flow","gross receipts as % of total paid-up capital",BOT,"derived: revenue / total_capital_outstanding",(-.08,.05,"judgement: combines revenue (-5/+2%) and total capital (-2/+4%) ranges"))
    add(y,"other",round(ln/gr,2),"ratio","stock","debt outstanding / annual gross receipts",BOT,"derived: debt_outstanding / revenue",R_RATIO)
    add(y,"other",round(t/gr,2),"ratio","stock","total capital outstanding / annual gross receipts",BOT,"derived: total_capital_outstanding / revenue",R_RATIO_T)
    add(y,"other",round((ln-pd)/gr,3),"ratio","flow","net debt raised in year / annual gross receipts",BOT,"derived: debt_raised / revenue",(-.28,.30,"judgement: dominated by the +/-25% range on the derived debt flow"))
    summ.append((y,round(ln/gr,2),round((ln+pf)/gr,2),round(t/gr,2),round(100*gr/t,2),round(ip+av,3),round(100*ln/t,1),round(ln-pd,3),round(sh-pe,3),round((ln-pd)/gr,3)))
    pe,pd=sh,ln

add(1844,"other",14.793,U,"flow","capital authorised by Railway Acts of 1844 (equity 11.121 + loans 3.672)",ODT,"primary statistic (Bankers' Magazine Sept 1846) as quoted by Odlyzko",R_AUTHQ)
add(1844,"other",11.121,U,"flow","share capital authorised by Railway Acts of 1844",ODT,"primary statistic as quoted by Odlyzko",R_AUTHQ)
add(1844,"other",3.672,U,"flow","loan powers authorised by Railway Acts of 1844",ODT,"primary statistic as quoted by Odlyzko",R_AUTHQ)
add(1845,"other",45.56,U,"flow","SHARE capital only authorised by Railway Acts of 1845 (2,700 miles); loan powers not included",ODT,"primary statistic (PP 1847-48 (731) LXIII.275) as quoted by Odlyzko",(-.36,.04,"source spread: Lardner (1846) gave 29.17 for share capital of 1845 Acts (Odlyzko considers that an error); official return 45.56"))
add(1846,"other",95.46,U,"flow","SHARE capital only authorised by Railway Acts of 1846 (4,593 miles per that return)",ODT,"primary statistic (PP 1847-48 (731) LXIII.275) as quoted by Odlyzko",R_AUTHQ)
auth={1846:(270,4538,132.617368),1847:(190,1354,39.460128),1848:(85,371,15.274237),1849:(34,16,3.911331),1850:(34,8,4.115632),1851:(61,135,9.553275),1852:(51,244,4.333834),1853:(106,940,15.517601),1854:(71,482,9.211602),1855:(73,363,9.192038)}
for y,(n,m,a) in auth.items():
    add(y,"other",round(a,3),U,"flow","money authorised to be raised (capital + loans) by Railway Acts passed in session",BOT,P,R_AUTH)
    add(y,"other",m,"miles","flow","length of new line authorised by Railway Acts passed in session",BOT,P,R_AUTHQ)
    add(y,"other",n,"count","flow","number of Railway Acts passed in session",BOT,P,R_EXACT)
add(1850,"other",362.8,U,"stock","cumulative capital authorised (shares + loans) to 1850",OD18,"primary official statistic as tabulated by Odlyzko",R_AUTHQ)
add(1855,"other",375.0,U,"stock","cumulative capital authorised (shares + loans) to 1855",OD18,"primary official statistic as tabulated by Odlyzko",R_AUTHQ)
add(1845,"other",71,U,"stock","capital raised (shares + loans) by lines in operation, Nov 1845 (Spackman, The Times 17 Nov 1845)",ODT,"contemporary compilation as quoted by Odlyzko",R_SPACK)
add(1845,"other",51,U,"stock","share-capital powers of sanctioned but incomplete lines, Nov 1845 (Spackman); plus 16 in loan powers",ODT,"contemporary compilation as quoted by Odlyzko",R_SPACK)
add(1845,"other",563,U,"stock","projected capital of 1,263 new schemes not yet sanctioned, Nov 1845 (Spackman)",ODT,"contemporary compilation as quoted by Odlyzko",(-.15,.25,"judgement: private tally of prospectuses; Spackman excluded schemes appearing later that month, so understatement likely"))

nom={1844:(39.6,3.7),1845:(158.0,15.6),1846:(129.0,24.8),1847:(94.4,36.0),1848:(79.0,48.5),1849:(78.8,57.0),1850:(69.4,53.9)}
for y,(n,p) in nom.items():
    add(y,"other",n,U,"stock","nominal (fully-called) share value of NEW railways listed in London, year-end; subset of industry",C10,"scholar estimate from Railway Times share lists",R_CAMP)
    add(y,"other",p,U,"stock","amount actually paid up on shares of NEW railways listed in London, year-end; subset of industry",C10,"scholar estimate from Railway Times share lists",R_CAMP)
add(1845,"other",167.9,"index","stock","Gayer-Rostow-Schwartz railway share price index, peak July 1845",ODT,"scholar index as cited by Odlyzko",(-.01,.01,"judgement: as-published index value; index composition, not transcription, is the real uncertainty"))
add(1849,"other",60.5,"index","stock","Gayer-Rostow-Schwartz railway share price index, trough October 1849 (-64% from peak)",ODT,"scholar index as cited by Odlyzko",(-.01,.01,"judgement: as-published index value; see peak-to-trough row for cross-index spread"))
add(1850,"other",-57.5,"percent","stock","railway share index peak (Aug 1845) to trough (Apr 1850), Campbell index",C14,"scholar estimate",(0,0,"source spread: Campbell (2014) -57.5%; Gayer-Rostow-Schwartz via Odlyzko -64%; Campbell-Turner VoxEU column -64.1% (search snippet only)"),lohi=(-64.1,-57.5))
add(1843,"other",4.4,"percent","flow","dividend/par ratio, railways established before the Mania",C14,"scholar estimate from Course of the Exchange",(-.10,.10,"judgement: sample of established listed railways only"))
add(1847,"other",7.0,"percent","flow","dividend/par ratio, peak",C14,"scholar estimate from Course of the Exchange",(-.10,.03,"source spread: Campbell 2014 gives 7.0, Campbell 2010 gives 7.2 for established railways; some dividends were paid out of capital, so true earned rate was lower"))
add(1852,"other",2.4,"percent","flow","dividend/par ratio of railway industry, low",C14,"scholar estimate; matches Board of Trade 2.40 for 1852",(-.25,.10,"source spread: Campbell 2.4 and Board of Trade 2.40 for 1852, but Board of Trade shows lower 1.83 in 1850"))
rows.sort(key=lambda r:(r[0],r[1]))
with open(OUT,"w",newline="") as f:
    w=csv.writer(f); w.writerow("year,metric,value,value_low,value_high,range_basis,unit,flow_or_stock,scope,source,source_url,quality_note".split(",")); w.writerows(rows)
print(len(rows))
for s in summ: print(*s)
for y in (1843,1844,1845,1846,1847): print(y, round(cap[y]/lr[y][2],1), round(100*lr[y][2]/cap[y],2))
