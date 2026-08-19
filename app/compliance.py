from .db import connect

def decision(platform: str, action: str) -> dict:
    c = connect(); row = c.execute('SELECT * FROM policies WHERE lower(platform)=lower(?)', (platform,)).fetchone(); c.close()
    if not row:
        return {'decision':'UNKNOWN','reason':'No policy record exists for this platform.','platform':platform,'action':action}
    field = {'discover':'discovery','read':'read_job','prepare':'prepare','fill':'fill','submit':'submit'}.get(action)
    val = row[field] if field else 'UNKNOWN'
    return {'decision':val,'reason':row['notes'],'platform':platform,'action':action}

def allowed(platform, action):
    return decision(platform, action)['decision'] in {'ALLOWED','AUTH_REQUIRED'}
