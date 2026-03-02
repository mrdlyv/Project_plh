import sys
import re

modal_html = """

  <!-- Service Details Modal -->
  <div class="modal fade" id="serviceModal" tabindex="-1" aria-labelledby="serviceModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered modal-lg">
      <div class="modal-content text-white" style="background: rgba(15, 20, 25, 0.95); backdrop-filter: blur(20px); border: 1px solid rgba(255,255,255,0.1); border-radius: 1rem; box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);">
        <div class="modal-header border-bottom border-white-10 p-4">
          <h4 class="modal-title d-flex align-items-center gap-3" id="serviceModalLabel">
            <div class="icon-square bg-accent text-white" style="width: 48px; height: 48px; border-radius: 12px; display: inline-flex; align-items: center; justify-content: center;">
              <i id="serviceModalIcon" class="bi bi-file-earmark-text fs-4"></i>
            </div>
            <span id="serviceModalTitle" class="fw-bold tracking-tight">Xidmət Adı</span>
          </h4>
          <button type="button" class="btn-close btn-close-white opacity-75" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-body p-4 p-md-5">
          <p id="serviceModalDesc" class="lead text-white-75 lh-lg mb-0" style="font-size: 1.15rem; font-weight: 300; letter-spacing: 0.2px;">Xidmət haqqında məlumat...</p>
        </div>
        <div class="modal-footer border-top border-white-10 p-4 d-flex justify-content-between align-items-center">
          <span class="small text-white-50"><i class="bi bi-shield-check text-accent me-1"></i> PROBIZ LEGAL HUB</span>
          <a href="#global-footer" class="btn btn-accent px-4 py-2 rounded-pill hover-lift shadow-sm" data-bs-dismiss="modal">İndi müraciət edin <i class="bi bi-arrow-right ms-2"></i></a>
        </div>
      </div>
    </div>
  </div>

  <script>
    document.addEventListener('DOMContentLoaded', function() {
      var serviceModal = document.getElementById('serviceModal');
      if (serviceModal) {
        serviceModal.addEventListener('show.bs.modal', function (event) {
          var button = event.relatedTarget;
          var title = button.getAttribute('data-title');
          var desc = button.getAttribute('data-desc');
          var icon = button.getAttribute('data-icon');
          
          serviceModal.querySelector('#serviceModalTitle').textContent = title;
          serviceModal.querySelector('#serviceModalDesc').textContent = desc;
          serviceModal.querySelector('#serviceModalIcon').className = 'bi ' + icon + ' fs-4';
        });
      }
    });
  </script>
"""

mega_menu = """<ul class="dropdown-menu shadow-lg p-3 dropdown-menu-dark border-white-10" aria-labelledby="practiceDropdown" style="width: 600px;">
              <div class="row g-2 m-0 w-100">
                <div class="col-md-6 px-1">
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Müqavilə hüququ" data-desc="Şirkətin təsərrufat fəliyyətinin tənzimlənməsi ilə əlaqədar olan alqı-satqı, icarə, xidmət, podrat və d. müqavilələrin tərtibi, hüquqi təhlili. Müqavilələrin (icarə, kirayə, xidmət, alqı-satqı, xidmət) hüquqi analizinin və risk qiymətləndirilməsinin həyata keçirilməsi" data-icon="bi-file-earmark-text"><i class="bi bi-file-earmark-text fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Müqavilə hüququ</span> <span class="badge bg-accent text-dark ms-2 mt-1" style="font-size:0.6rem;">Favori</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Korporativ Hüquq" data-desc="Şirkətin (MMC,QSC,ASC və.d) yaradılması, təşkilatı hüquqi formasına, idarə etməsinə və d. məsələlərə dair məsləhətlərin verilməsi, səhmlərin yerləşdirilməsi, səhmlərə xidmətin təşkili və buraxılmasına dair xidmətlərin, şirkətin ləğvi prosesinin həyata keçirilməsi, reyestr məlumatlarında dəyişikliyin dövlət qeydiyyatı" data-icon="bi-building"><i class="bi bi-building fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Korporativ Hüquq</span> <span class="badge bg-accent text-dark ms-2 mt-1" style="font-size:0.6rem;">Favori</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Debitor Borcların qaytarılması" data-desc="Şirkətin, fərdi sahibkarların, fiziki şəxslərin borclarının qaytarılması üzrə məhkəməyə qədər pretenziya qaydasında tələb olunan prosedurların həyata keçirilməsi, məhkəmələrdə təmsilçilik və müdafiə, həmçinin məhkəmə qərarlarının icra mərhələsində dəstək" data-icon="bi-cash-coin"><i class="bi bi-cash-coin fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Debitor Borcların qaytarılması</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Biznes hüququ və müdafiə" data-desc="Biznes proseslərinin hüquqi tənzimlənməsi, biznes proseslərinin hüquqi risklərdən və məhkəmə çəkişmələrindən qorunması" data-icon="bi-shield-check"><i class="bi bi-shield-check fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Biznes hüququ və müdafiə</span> <span class="badge bg-accent text-dark ms-2 mt-1" style="font-size:0.6rem;">Favori</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Əqli Mülkiyyət və İnnovasiya aktivləri" data-desc="Patent və Əmtəə Nişanlarının Ekspertizası Mərkəzi tərəfindən müraciəti edilmiş əmtəə nişanının ekspertizası, patent, əmtəə nişanları və müəlliflik hüquqlarının qorunması üçün müvafiq sənədləşmənin aparılması,əmtəə nişanı üzrə ödənişin həyata keçirilməsi və şəhadətnamənin alınması, əmtəə nişanlarının mövcudluğu üzrə axtarış, əmtəə nişanlarının, patentlərin qeydiyyatı, qeydiyyatdan şikayət verilməsi, əqli mükiyyət üzrə mübahisələrin həlli." data-icon="bi-lightbulb"><i class="bi bi-lightbulb fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Əqli Mülkiyyət və İnnovasiya...</span> <span class="badge bg-accent text-dark ms-2 mt-1" style="font-size:0.6rem;">Favori</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Əmək hüququ" data-desc="İşçi ilə İşəgötürən arasında baş verən əmək mübahisələri üzrə hüquqi yardım, əmək müqavilələrinin, daxili siyasətlər (korporativ davranış qaydaları və s.) kimi hüquqi sənədlərin hazırlanması və təhlili,maddi məsuliyyət müqavilələri, məxfiliyin qorunması üzrə müqavilələrin tərtibi, ödəniş cədvəli sisteminin yaradılması,kadr (HR) siyasəti prosedurlarının hazırlanması" data-icon="bi-person-workspace"><i class="bi bi-person-workspace fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Əmək hüququ</span></a></li>
                </div>
                <div class="col-md-6 px-1">
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Vəkil Xidməti" data-desc="Hüququn müxtəlif sahələri üzrə ixtisaslaşması olan peşəkar vəkilllər təfindən idarə müəssisə və təşkilatlarda, dövlət və qeyri dövlət orqanlarında, publik hüquqi şəxslərdə, məhkəmələrdə təmsilçilik, hüquqların müdafiəsinin həyata keçirilməsi" data-icon="bi-person-badge"><i class="bi bi-person-badge fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Vəkil Xidməti</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Ailə hüququ" data-desc="Ailə hüquq münasibətlərindən irəli gələn mübahisələr, mediasiya prosesinin tənzimlənməsi,mənzilə qeydiyyat, qeydiyyatdan çıxarma, əmlak bölgüsü, uşaqların hüquqi rejimi, alimentin müəyyən edilməsi və indeksasiyası" data-icon="bi-people"><i class="bi bi-people fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Ailə hüququ</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Cinayət hüququ" data-desc="Şirkətin təsərrufat fəaliyyəti ilə əlaqədar üzləşdiyi bütün növ cinayət tərkibli qanunsuz hərəkətlərin hüquqi sənədləşdirilməsi, müvafiq orqanlara müraciət edilməsi, istintaq zamanı və məhkəmədə hüquqi müşayiət" data-icon="bi-bank"><i class="bi bi-bank fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Cinayət hüququ</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="İnzibati Hüquq" data-desc="Dövlət orqanlarının, eləcə də qeyri-dövlət qurumlarının qərarlarının ləğvi, arzuladığınız inzibati aktların qəbul olunmasından imtina olunduqda və qanunla müəyyən olunmuş digər hallarda inzibati məhkəmələrə müraciət edilməsi. İnzibati tənbeh tətbiq etmə ilə əlaqədar qərarlardan məhkəməyə şikayət edilməsi" data-icon="bi-journal-check"><i class="bi bi-journal-check fs-5 text-accent me-3"></i> <span class="text-wrap text-white">İnzibati Hüquq</span></a></li>
                  <li><a class="dropdown-item py-2 d-flex align-items-center rounded hover-opacity-100" href="#" data-bs-toggle="modal" data-bs-target="#serviceModal" data-title="Daşınar və Daşınmaz əmlak" data-desc="Bakıda və regionlarda alqı-satqı,daşınmaz əmlaka dair hüquqmüəyyənedici sənədlərin qanuniliyinə dair ekspertiza, əmlak mübahisələri üzrə hüquqi yardım" data-icon="bi-house"><i class="bi bi-house fs-5 text-accent me-3"></i> <span class="text-wrap text-white">Daşınar və Daşınmaz əmlak</span></a></li>
                </div>
              </div>
            </ul>"""

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace Dropdown
    start_pattern = r'<ul class="dropdown-menu[^>]*aria-labelledby="practiceDropdown"[^>]*>'
    end_pattern = r'</ul>'
    
    match = re.search(start_pattern, content)
    if match:
        start_idx = match.start()
        end_idx = content.find(end_pattern, start_idx) + len(end_pattern)
        content = content[:start_idx] + mega_menu + content[end_idx:]
        
    # Inject Modal
    if "serviceModal" not in content:
        script_tag_idx = content.rfind('<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/js/bootstrap.bundle.min.js"></script>')
        if script_tag_idx != -1:
            content = content[:script_tag_idx] + modal_html + '\n  ' + content[script_tag_idx:]
            
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

update_file('c:/Users/Lenovo/Desktop/Project PLH/Project/index/index.html')
update_file('c:/Users/Lenovo/Desktop/Project PLH/Project/about/about.html')
print("Successfully updated both files!")
