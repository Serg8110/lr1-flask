from flask import Flask, render_template
from flask_wtf import FlaskForm, RecaptchaField
from wtforms import StringField, FloatField, SubmitField
from wtforms.validators import DataRequired, NumberRange
from flask_wtf.file import FileField, FileAllowed, FileRequired
from flask_bootstrap import Bootstrap
from werkzeug.utils import secure_filename
from PIL import Image
import os
import imgproc

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret'
app.config['RECAPTCHA_USE_SSL'] = False
app.config['RECAPTCHA_PUBLIC_KEY'] = '6LfUWFIuAAAAADkH1UmdUorLAleLZU9kBSFbGXmr'
app.config['RECAPTCHA_PRIVATE_KEY'] = '6LfUWFIuAAAAAELtglGEeDW82QiSokN81LmwEl3y'
app.config['RECAPTCHA_OPTIONS'] = {'theme': 'white'}
bootstrap = Bootstrap(app)

class BrightForm(FlaskForm):
    openid = StringField('openid', validators=[DataRequired()])
    upload = FileField('Load image', validators=[
        FileRequired(),
        FileAllowed(['jpg', 'png', 'jpeg'], 'Images only!')])
    level = FloatField('Уровень яркости (-100...100)',
                       validators=[DataRequired(), NumberRange(-100, 100)])
    recaptcha = RecaptchaField()
    submit = SubmitField('send')

@app.route('/bright', methods=['GET', 'POST'])
def bright():
    form = BrightForm()
    filename = None
    hist_before = hist_after = None
    if form.validate_on_submit():
        filename = os.path.join('./static',
                                secure_filename(form.upload.data.filename))
        form.upload.data.save(filename)
        img = Image.open(filename)
        factor = max(0.01, 1.0 + form.level.data / 100.0)
        img_after = imgproc.change_brightness(img, factor)
        out_name = 'bright_' + os.path.basename(filename)
        out_path = os.path.join('./static', out_name)
        img_after.save(out_path)
        h = imgproc.save_histograms(img, img_after)
        hist_before = 'static/' + os.path.basename(h['before'])
        hist_after = 'static/' + os.path.basename(h['after'])
        filename = 'static/' + out_name   # <-- исправлено
    return render_template('bright.html', form=form, image_name=filename,
                           hist_before=hist_before, hist_after=hist_after)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)