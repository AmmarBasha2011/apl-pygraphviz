"""مولّد تلقائياً — مكتبة pygraphviz لـ APL.

مكتبة pygraphviz للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pygraphviz، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYGRAPHVIZ_FUNCS = {
    "بيجرافيز_اجراف_A_جراف": "pygraphviz.agraph.AGraph",
    "بيجرافيز_اجراف_A_جراف_أضف_دورة": "pygraphviz.agraph.AGraph.add_cycle",
    "بيجرافيز_اجراف_A_جراف_أضف_سوبجراف": "pygraphviz.agraph.AGraph.add_subgraph",
    "بيجرافيز_اجراف_A_جراف_أضف_مسار": "pygraphviz.agraph.AGraph.add_path",
    "بيجرافيز_اجراف_A_جراف_أضف_نود": "pygraphviz.agraph.AGraph.add_node",
    "بيجرافيز_اجراف_A_جراف_أضف_نوديس_فروم": "pygraphviz.agraph.AGraph.add_nodes_from",
    "بيجرافيز_اجراف_A_جراف_أضف_يدج": "pygraphviz.agraph.AGraph.add_edge",
    "بيجرافيز_اجراف_A_جراف_أضف_يدجيس_فروم": "pygraphviz.agraph.AGraph.add_edges_from",
    "بيجرافيز_اجراف_A_جراف_أغلق": "pygraphviz.agraph.AGraph.close",
    "بيجرافيز_اجراف_A_جراف_إلى_ديريكتيد": "pygraphviz.agraph.AGraph.to_directed",
    "بيجرافيز_اجراف_A_جراف_إلى_نص": "pygraphviz.agraph.AGraph.to_string",
    "بيجرافيز_اجراف_A_جراف_إلى_ونديريكتيد": "pygraphviz.agraph.AGraph.to_undirected",
    "بيجرافيز_اجراف_A_جراف_احذف_سوبجراف": "pygraphviz.agraph.AGraph.delete_subgraph",
    "بيجرافيز_اجراف_A_جراف_احذف_سوبجراف_2": "pygraphviz.agraph.AGraph.remove_subgraph",
    "بيجرافيز_اجراف_A_جراف_احذف_نود": "pygraphviz.agraph.AGraph.delete_node",
    "بيجرافيز_اجراف_A_جراف_احذف_نود_2": "pygraphviz.agraph.AGraph.remove_node",
    "بيجرافيز_اجراف_A_جراف_احذف_نوديس_فروم": "pygraphviz.agraph.AGraph.delete_nodes_from",
    "بيجرافيز_اجراف_A_جراف_احذف_نوديس_فروم_2": "pygraphviz.agraph.AGraph.remove_nodes_from",
    "بيجرافيز_اجراف_A_جراف_احذف_يدج": "pygraphviz.agraph.AGraph.delete_edge",
    "بيجرافيز_اجراف_A_جراف_احذف_يدج_2": "pygraphviz.agraph.AGraph.remove_edge",
    "بيجرافيز_اجراف_A_جراف_احذف_يدجيس_فروم": "pygraphviz.agraph.AGraph.delete_edges_from",
    "بيجرافيز_اجراف_A_جراف_احذف_يدجيس_فروم_2": "pygraphviz.agraph.AGraph.remove_edges_from",
    "بيجرافيز_اجراف_A_جراف_اسيكليك": "pygraphviz.agraph.AGraph.acyclic",
    "بيجرافيز_اجراف_A_جراف_اعكس": "pygraphviz.agraph.AGraph.reverse",
    "بيجرافيز_اجراف_A_جراف_اقرأ": "pygraphviz.agraph.AGraph.read",
    "بيجرافيز_اجراف_A_جراف_اكتب": "pygraphviz.agraph.AGraph.write",
    "بيجرافيز_اجراف_A_جراف_امسح": "pygraphviz.agraph.AGraph.clear",
    "بيجرافيز_اجراف_A_جراف_انسخ": "pygraphviz.agraph.AGraph.copy",
    "بيجرافيز_اجراف_A_جراف_اوت_ديجري": "pygraphviz.agraph.AGraph.out_degree",
    "بيجرافيز_اجراف_A_جراف_اوت_ديجري_تكرار": "pygraphviz.agraph.AGraph.out_degree_iter",
    "بيجرافيز_اجراف_A_جراف_اوت_نيغبورس": "pygraphviz.agraph.AGraph.out_neighbors",
    "بيجرافيز_اجراف_A_جراف_اوت_يدجيس": "pygraphviz.agraph.AGraph.out_edges",
    "بيجرافيز_اجراف_A_جراف_اوت_يدجيس_تكرار": "pygraphviz.agraph.AGraph.out_edges_iter",
    "بيجرافيز_اجراف_A_جراف_بريديسيسورس": "pygraphviz.agraph.AGraph.predecessors",
    "بيجرافيز_اجراف_A_جراف_بريديسيسورس_تكرار": "pygraphviz.agraph.AGraph.predecessors_iter",
    "بيجرافيز_اجراف_A_جراف_تريد": "pygraphviz.agraph.AGraph.tred",
    "بيجرافيز_اجراف_A_جراف_جلب_اسم": "pygraphviz.agraph.AGraph.get_name",
    "بيجرافيز_اجراف_A_جراف_جلب_سوبجراف": "pygraphviz.agraph.AGraph.get_subgraph",
    "بيجرافيز_اجراف_A_جراف_جلب_نود": "pygraphviz.agraph.AGraph.get_node",
    "بيجرافيز_اجراف_A_جراف_جلب_يدج": "pygraphviz.agraph.AGraph.get_edge",
    "بيجرافيز_اجراف_A_جراف_دراو": "pygraphviz.agraph.AGraph.draw",
    "بيجرافيز_اجراف_A_جراف_ديجري": "pygraphviz.agraph.AGraph.degree",
    "بيجرافيز_اجراف_A_جراف_ديجري_تكرار": "pygraphviz.agraph.AGraph.degree_iter",
    "بيجرافيز_اجراف_A_جراف_رقم_من_نوديس": "pygraphviz.agraph.AGraph.number_of_nodes",
    "بيجرافيز_اجراف_A_جراف_رقم_من_يدجيس": "pygraphviz.agraph.AGraph.number_of_edges",
    "بيجرافيز_اجراف_A_جراف_سوبجراف": "pygraphviz.agraph.AGraph.subgraph",
    "بيجرافيز_اجراف_A_جراف_سوبجراف_بارينت": "pygraphviz.agraph.AGraph.subgraph_parent",
    "بيجرافيز_اجراف_A_جراف_سوبجراف_روت": "pygraphviz.agraph.AGraph.subgraph_root",
    "بيجرافيز_اجراف_A_جراف_سوبجرافس": "pygraphviz.agraph.AGraph.subgraphs",
    "بيجرافيز_اجراف_A_جراف_سوبجرافس_تكرار": "pygraphviz.agraph.AGraph.subgraphs_iter",
    "بيجرافيز_اجراف_A_جراف_سوكسيسورس": "pygraphviz.agraph.AGraph.successors",
    "بيجرافيز_اجراف_A_جراف_سوكسيسورس_تكرار": "pygraphviz.agraph.AGraph.successors_iter",
    "بيجرافيز_اجراف_A_جراف_فروم_نص": "pygraphviz.agraph.AGraph.from_string",
    "بيجرافيز_اجراف_A_جراف_لياوت": "pygraphviz.agraph.AGraph.layout",
    "بيجرافيز_اجراف_A_جراف_نص": "pygraphviz.agraph.AGraph.string",
    "بيجرافيز_اجراف_A_جراف_نص_نوب": "pygraphviz.agraph.AGraph.string_nop",
    "بيجرافيز_اجراف_A_جراف_نوديس": "pygraphviz.agraph.AGraph.nodes",
    "بيجرافيز_اجراف_A_جراف_نوديس_تكرار": "pygraphviz.agraph.AGraph.nodes_iter",
    "بيجرافيز_اجراف_A_جراف_نيغبورس": "pygraphviz.agraph.AGraph.neighbors",
    "بيجرافيز_اجراف_A_جراف_نيغبورس_تكرار": "pygraphviz.agraph.AGraph.neighbors_iter",
    "بيجرافيز_اجراف_A_جراف_هل_ديريكتيد": "pygraphviz.agraph.AGraph.is_directed",
    "بيجرافيز_اجراف_A_جراف_هل_صارم": "pygraphviz.agraph.AGraph.is_strict",
    "بيجرافيز_اجراف_A_جراف_هل_ونديريكتيد": "pygraphviz.agraph.AGraph.is_undirected",
    "بيجرافيز_اجراف_A_جراف_وردير": "pygraphviz.agraph.AGraph.order",
    "بيجرافيز_اجراف_A_جراف_ونفلاتين": "pygraphviz.agraph.AGraph.unflatten",
    "بيجرافيز_اجراف_A_جراف_يتيراوتديجري": "pygraphviz.agraph.AGraph.iteroutdegree",
    "بيجرافيز_اجراف_A_جراف_يتيراوتيدجيس": "pygraphviz.agraph.AGraph.iteroutedges",
    "بيجرافيز_اجراف_A_جراف_يتيربريد": "pygraphviz.agraph.AGraph.iterpred",
    "بيجرافيز_اجراف_A_جراف_يتيرديجري": "pygraphviz.agraph.AGraph.iterdegree",
    "بيجرافيز_اجراف_A_جراف_يتيرسوك": "pygraphviz.agraph.AGraph.itersucc",
    "بيجرافيز_اجراف_A_جراف_يتيرنوديس": "pygraphviz.agraph.AGraph.iternodes",
    "بيجرافيز_اجراف_A_جراف_يتيرنيغبورس": "pygraphviz.agraph.AGraph.iterneighbors",
    "بيجرافيز_اجراف_A_جراف_يتيريدجيس": "pygraphviz.agraph.AGraph.iteredges",
    "بيجرافيز_اجراف_A_جراف_يتيرينديجري": "pygraphviz.agraph.AGraph.iterindegree",
    "بيجرافيز_اجراف_A_جراف_يتيرينيدجيس": "pygraphviz.agraph.AGraph.iterinedges",
    "بيجرافيز_اجراف_A_جراف_يدجيس": "pygraphviz.agraph.AGraph.edges",
    "بيجرافيز_اجراف_A_جراف_يدجيس_تكرار": "pygraphviz.agraph.AGraph.edges_iter",
    "بيجرافيز_اجراف_A_جراف_يملك_نود": "pygraphviz.agraph.AGraph.has_node",
    "بيجرافيز_اجراف_A_جراف_يملك_نيغبور": "pygraphviz.agraph.AGraph.has_neighbor",
    "بيجرافيز_اجراف_A_جراف_يملك_يدج": "pygraphviz.agraph.AGraph.has_edge",
    "بيجرافيز_اجراف_A_جراف_ين_ديجري": "pygraphviz.agraph.AGraph.in_degree",
    "بيجرافيز_اجراف_A_جراف_ين_ديجري_تكرار": "pygraphviz.agraph.AGraph.in_degree_iter",
    "بيجرافيز_اجراف_A_جراف_ين_نيغبورس": "pygraphviz.agraph.AGraph.in_neighbors",
    "بيجرافيز_اجراف_A_جراف_ين_يدجيس": "pygraphviz.agraph.AGraph.in_edges",
    "بيجرافيز_اجراف_A_جراف_ين_يدجيس_تكرار": "pygraphviz.agraph.AGraph.in_edges_iter",
    "بيجرافيز_اجراف_اتريبوت": "pygraphviz.agraph.Attribute",
    "بيجرافيز_اجراف_اتريبوت_مفاتيح": "pygraphviz.agraph.Attribute.keys",
    "بيجرافيز_اجراف_اتريبوت_يتيريتيمس": "pygraphviz.agraph.Attribute.iteritems",
    "بيجرافيز_اجراف_اتريبوت_يملك_مفتاح": "pygraphviz.agraph.Attribute.has_key",
    "بيجرافيز_اجراف_بيب_ريدير": "pygraphviz.agraph.PipeReader",
    "بيجرافيز_اجراف_بيب_ريدير_شغّل": "pygraphviz.agraph.PipeReader.run",
    "بيجرافيز_اجراف_دوت_خطأ": "pygraphviz.agraph.DotError",
    "بيجرافيز_اجراف_عنصر_اتريبوت": "pygraphviz.agraph.ItemAttribute",
    "بيجرافيز_اجراف_عنصر_اتريبوت_إلى_قاموس": "pygraphviz.agraph.ItemAttribute.to_dict",
    "بيجرافيز_اجراف_عنصر_اتريبوت_يتيريتيمس": "pygraphviz.agraph.ItemAttribute.iteritems",
    "بيجرافيز_اجراف_نود": "pygraphviz.agraph.Node",
    "بيجرافيز_اجراف_نود_جلب_اسم": "pygraphviz.agraph.Node.get_name",
    "بيجرافيز_اجراف_نود_جلب_هاندل": "pygraphviz.agraph.Node.get_handle",
    "بيجرافيز_اجراف_يدج": "pygraphviz.agraph.Edge",
    "بيجرافيز_اجراف_يدج_جلب_اسم": "pygraphviz.agraph.Edge.get_name",
    "بيجرافيز_جرافيز_اجاتر": "pygraphviz.graphviz.agattr",
    "بيجرافيز_جرافيز_اجاتر_لابيل": "pygraphviz.graphviz.agattr_label",
    "بيجرافيز_جرافيز_اجاترديفال": "pygraphviz.graphviz.agattrdefval",
    "بيجرافيز_جرافيز_اجاترسيم": "pygraphviz.graphviz.agattrsym",
    "بيجرافيز_جرافيز_اجاترنام": "pygraphviz.graphviz.agattrname",
    "بيجرافيز_جرافيز_اجبارينت": "pygraphviz.graphviz.agparent",
    "بيجرافيز_جرافيز_اجبرفنود": "pygraphviz.graphviz.agprvnode",
    "بيجرافيز_جرافيز_اجتيل": "pygraphviz.graphviz.agtail",
    "بيجرافيز_جرافيز_اجديجري": "pygraphviz.graphviz.agdegree",
    "بيجرافيز_جرافيز_اجديلسوبج": "pygraphviz.graphviz.agdelsubg",
    "بيجرافيز_جرافيز_اجديلنود": "pygraphviz.graphviz.agdelnode",
    "بيجرافيز_جرافيز_اجديليدج": "pygraphviz.graphviz.agdeledge",
    "بيجرافيز_جرافيز_اجرافنيو": "pygraphviz.graphviz.agraphnew",
    "بيجرافيز_جرافيز_اجرافوف": "pygraphviz.graphviz.agraphof",
    "بيجرافيز_جرافيز_اجروت": "pygraphviz.graphviz.agroot",
    "بيجرافيز_جرافيز_اجريد": "pygraphviz.graphviz.agread",
    "بيجرافيز_جرافيز_اجسافيسيت": "pygraphviz.graphviz.agsafeset",
    "بيجرافيز_جرافيز_اجسافيسيت_لابيل": "pygraphviz.graphviz.agsafeset_label",
    "بيجرافيز_جرافيز_اجسوبج": "pygraphviz.graphviz.agsubg",
    "بيجرافيز_جرافيز_اجسوبنود": "pygraphviz.graphviz.agsubnode",
    "بيجرافيز_جرافيز_اجسوبيدج": "pygraphviz.graphviz.agsubedge",
    "بيجرافيز_جرافيز_اجسيت": "pygraphviz.graphviz.agset",
    "بيجرافيز_جرافيز_اجفستاوت": "pygraphviz.graphviz.agfstout",
    "بيجرافيز_جرافيز_اجفستسوبج": "pygraphviz.graphviz.agfstsubg",
    "بيجرافيز_جرافيز_اجفستنود": "pygraphviz.graphviz.agfstnode",
    "بيجرافيز_جرافيز_اجفستيدج": "pygraphviz.graphviz.agfstedge",
    "بيجرافيز_جرافيز_اجفستين": "pygraphviz.graphviz.agfstin",
    "بيجرافيز_جرافيز_اجكسجيت": "pygraphviz.graphviz.agxget",
    "بيجرافيز_جرافيز_اجكسيت": "pygraphviz.graphviz.agxset",
    "بيجرافيز_جرافيز_اجكلوس": "pygraphviz.graphviz.agclose",
    "بيجرافيز_جرافيز_اجلستنود": "pygraphviz.graphviz.aglstnode",
    "بيجرافيز_جرافيز_اجناميوف": "pygraphviz.graphviz.agnameof",
    "بيجرافيز_جرافيز_اجنكستاتر": "pygraphviz.graphviz.agnxtattr",
    "بيجرافيز_جرافيز_اجنكستاوت": "pygraphviz.graphviz.agnxtout",
    "بيجرافيز_جرافيز_اجنكستسوبج": "pygraphviz.graphviz.agnxtsubg",
    "بيجرافيز_جرافيز_اجنكستنود": "pygraphviz.graphviz.agnxtnode",
    "بيجرافيز_جرافيز_اجنكستيدج": "pygraphviz.graphviz.agnxtedge",
    "بيجرافيز_جرافيز_اجنكستين": "pygraphviz.graphviz.agnxtin",
    "بيجرافيز_جرافيز_اجنود": "pygraphviz.graphviz.agnode",
    "بيجرافيز_جرافيز_اجنوديس": "pygraphviz.graphviz.agnnodes",
    "بيجرافيز_جرافيز_اجنيدجيس": "pygraphviz.graphviz.agnedges",
    "بيجرافيز_جرافيز_اجوبين": "pygraphviz.graphviz.agopen",
    "بيجرافيز_جرافيز_اجوريت": "pygraphviz.graphviz.agwrite",
    "بيجرافيز_جرافيز_اجيت": "pygraphviz.graphviz.agget",
    "بيجرافيز_جرافيز_اجيدج": "pygraphviz.graphviz.agedge",
    "بيجرافيز_جرافيز_اجيدنود": "pygraphviz.graphviz.agidnode",
    "بيجرافيز_جرافيز_اجيديدج": "pygraphviz.graphviz.agidedge",
    "بيجرافيز_جرافيز_اجيستريكت": "pygraphviz.graphviz.agisstrict",
    "بيجرافيز_جرافيز_اجيسديريكتيد": "pygraphviz.graphviz.agisdirected",
    "بيجرافيز_جرافيز_اجيسونديريكتيد": "pygraphviz.graphviz.agisundirected",
    "بيجرافيز_جرافيز_اغيد": "pygraphviz.graphviz.aghead",
    "بيجرافيز_جرافيز_جف_ريندير": "pygraphviz.graphviz.gvRender",
    "بيجرافيز_جرافيز_جف_ريندير_بيانات": "pygraphviz.graphviz.gvRenderData",
    "بيجرافيز_جرافيز_جف_ريندير_فيلينام": "pygraphviz.graphviz.gvRenderFilename",
    "بيجرافيز_جرافيز_جف_فري_ريندير_بيانات": "pygraphviz.graphviz.gvFreeRenderData",
    "بيجرافيز_جرافيز_جف_فري_كونتيكست": "pygraphviz.graphviz.gvFreeContext",
    "بيجرافيز_جرافيز_جف_فري_لياوت": "pygraphviz.graphviz.gvFreeLayout",
    "بيجرافيز_جرافيز_جف_كونتيكست": "pygraphviz.graphviz.gvContext",
    "بيجرافيز_جرافيز_جف_كونتيكست_ويث_بويلتينس": "pygraphviz.graphviz.gvContextWithBuiltins",
    "بيجرافيز_جرافيز_جف_لياوت": "pygraphviz.graphviz.gvLayout",
    "بيجرافيز_سكرابير_PNG_سكرابير": "pygraphviz.scraper.PNGScraper",
}

PYGRAPHVIZ_CONSTS = {
    "بيجرافيز_جرافيز_MAJOR_فيرسيون": "pygraphviz.GRAPHVIZ_MAJOR_VERSION",
    "بيجرافيز_جرافيز_MINOR_فيرسيون": "pygraphviz.GRAPHVIZ_MINOR_VERSION",
    "بيجرافيز_جرافيز_PATCH_فيرسيون": "pygraphviz.GRAPHVIZ_PATCH_VERSION",
    "بيجرافيز_جرافيز_اجاوتيدج": "pygraphviz.graphviz.AGOUTEDGE",
    "بيجرافيز_جرافيز_اجراف": "pygraphviz.graphviz.AGRAPH",
    "بيجرافيز_جرافيز_اجنود_2": "pygraphviz.graphviz.AGNODE",
    "بيجرافيز_جرافيز_اجيدج_2": "pygraphviz.graphviz.AGEDGE",
    "بيجرافيز_جرافيز_اجينيدج": "pygraphviz.graphviz.AGINEDGE",
    "بيجرافيز_جرافيز_جرافيز_MAJOR_فيرسيون": "pygraphviz.graphviz.GRAPHVIZ_MAJOR_VERSION",
    "بيجرافيز_جرافيز_جرافيز_MINOR_فيرسيون": "pygraphviz.graphviz.GRAPHVIZ_MINOR_VERSION",
    "بيجرافيز_جرافيز_جرافيز_PATCH_فيرسيون": "pygraphviz.graphviz.GRAPHVIZ_PATCH_VERSION",
}

IMPORT_MODULES = ['pygraphviz', 'pygraphviz.agraph', 'pygraphviz.graphviz', 'pygraphviz.scraper']
IMPORT_CHECK = r"(?<![\w.])(?:pygraphviz)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYGRAPHVIZ_HELP = [
    "# pygraphviz - مكتبة pygraphviz للغة APL",
]

_PYGRAPHVIZ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pygraphviz_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYGRAPHVIZ_CONSTS:
        return PYGRAPHVIZ_CONSTS[word]
    if word in PYGRAPHVIZ_FUNCS:
        return PYGRAPHVIZ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYGRAPHVIZ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYGRAPHVIZ_TOKEN.sub(_pygraphviz_replace, text)
