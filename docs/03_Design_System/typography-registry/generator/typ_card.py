import json
d=json.load(open('/tmp/typ.json'))
data=json.dumps(dict(S=d['S'],CP=d['CP'],DEC=d['DEC'],FAM=d['FAM'],W=d['W']),ensure_ascii=False,separators=(',',':'))
open('/mnt/project-files/design-center/site/project/components/TypographyStudio/preview.html','w').write(open('/home/user/gen/typ_card_tpl.html').read().replace('__DATA__',data))
print('ok')
