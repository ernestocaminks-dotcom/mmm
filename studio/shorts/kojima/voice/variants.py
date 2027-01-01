S=1.18
def v(*a): return [(x,s) if isinstance(x,str) else x for x in a for s in (S,)]
V={
"unpaid":v(B["unpaid"],"ˌʌnpˈAd. ðə dɹˈIvəɹ sˈɛz.","ˈʌnpˈAd, ðə dɹˈIvəɹ sˈɛz.",("ˌʌnpˈAd, ðə dɹˈIvəɹ sˈɛz.",1.05),("ʌn pˈAd, ðə dɹˈIvəɹ sˈɛz.",1.08)),
"notice":v(B["notice"],B["notice"].replace("bᵻfˌoɹ","bifˈoɹ"),(B["notice"].replace("bᵻfˌoɹ","bɪfˈɔɹ"),1.14)),
"rain":v(B["rain"],"ˈɪn hˈɛvi ɹˈAn.",("ˈɪn hˈɛvi ɹˈAn.",1.05),("ɪn hˈɛvi ɹˈAn.",1.0)),
"you":v(B["you"],"wˈʊd jˈu hæv ɹˈAst ɪt?",("wˈʊd ju hæv ɹˈAst ɪt?",1.02),("wˈʊd ju hˌæv ɹˈAsd ɪt?",1.0)),
"last":v(B["last"],"hˈi fˈɪnɪʃᵻz ᵻlˈɛvənθ, lˈæst ʌv ðə kˈɑɹz ðæt ɑɹ".split(" ðæt")[0]+" stˈɪl ɹˈʌnɪŋ.",(B["last"],1.1)),
"race":v(B["race"],"ðˈɪs"+B["race"][B["race"].index(" "):]),
"friday":v(B["friday"],(B["friday"],1.05)),
"unhurt":v(B["unhurt"],"ðˈə"+B["unhurt"][B["unhurt"].index(" "):]),
}
