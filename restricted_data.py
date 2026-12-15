"""Load official cached data through an explicit data-constructor allowlist."""
import pickle,io,collections,builtins,importlib
_ALLOWED={
 ('collections','defaultdict'):collections.defaultdict,
 ('builtins','dict'):dict,('builtins','set'):set,('builtins','slice'):slice,
}
for module,names in {
 'numpy':['dtype','ndarray'],
 'numpy.core.numeric':['_frombuffer'],
 'numpy.core.multiarray':['_reconstruct','scalar'],
 'pandas.core.frame':['DataFrame'],
 'pandas.core.series':['Series'],
 'pandas.core.internals.managers':['BlockManager','SingleBlockManager'],
 'pandas._libs.internals':['_unpickle_block'],
 'pandas.core.indexes.base':['_new_Index','Index'],
 'pandas.core.indexes.range':['RangeIndex'],
}.items():
 m=importlib.import_module(module)
 for name in names:_ALLOWED[module,name]=getattr(m,name)
class DataOnly(pickle.Unpickler):
 def find_class(self,module,name):
  if (module,name) not in _ALLOWED:raise pickle.UnpicklingError('Unreviewed data constructor: '+module+'.'+name)
  return _ALLOWED[module,name]
 def persistent_load(self,pid):raise pickle.UnpicklingError('Persistent references prohibited')
def loads(data):return DataOnly(io.BytesIO(data)).load()
