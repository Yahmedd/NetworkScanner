"""Desktop interface for Nmap host discovery and scans."""
import logging
import sys
import threading
import time
from ipaddress import ip_address, ip_network

import nmap
from PySide6.QtCore import QObject, Signal
from PySide6.QtWidgets import QApplication, QFileDialog, QMainWindow, QMessageBox, QTableWidgetItem

from interface import Ui_MainWindow

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

DISCOVERY = {
    "Standard": "-sn --max-retries 2",
    "ARP": "-sn -PR --max-retries 2",
    "Ping": "-sn -PE --max-retries 2",
}
SCANS = {
    "TCP scan": "-sT -T4 --max-retries 2",
    "UDP scan": "-sU -T4 --max-retries 2 --top-ports 100",
    "SYN scan": "-sS -T4 --max-retries 2",
    "Discovery scripts": "--script=discovery",
    "Vulnerability scan": "-sV --script vuln --max-retries 2",
    "OS detection": "-O --osscan-guess -T4 --max-retries 2",
}


def hosts_from(result):
    """Turn a discovery result into one dict per host that answered."""
    hosts = []
    for address, data in result.get("scan", {}).items():
        if data.get("status", {}).get("state") != "up":
            continue
        mac = data.get("addresses", {}).get("mac", "")
        names = [h["name"] for h in data.get("hostnames", []) if h.get("name")]
        hosts.append({"ip": address, "hostname": names[0] if names else "", "mac": mac,
                      "vendor": data.get("vendor", {}).get(mac, "")})
    return sorted(hosts, key=lambda h: ip_address(h["ip"]))


def scan_report(result):
    """Format a port scan result as text."""
    lines = []
    for host, data in result.get("scan", {}).items():
        lines += [f"{host} is {data.get('status', {}).get('state', 'unknown')}"]
        for match in data.get("osmatch", []):
            lines += [f"  OS: {match['name']} ({match['accuracy']}% match)"]
        for proto in ("tcp", "udp"):
            if data.get(proto):
                lines += ["", f"  {'PORT':<12}{'STATE':<16}SERVICE"]
            for port, info in data.get(proto, {}).items():
                service = " ".join(filter(None, (info.get("name"), info.get("product"), info.get("version"))))
                lines += [f"  {f'{port}/{proto}':<12}{info.get('state', 'unknown'):<16}{service or 'unknown'}"]
                lines += [f"      {name}: {output.strip()}" for name, output in info.get("script", {}).items()]
        for script in data.get("hostscript", []):
            lines += ["", f"  {script['id']}", f"      {script['output'].strip()}"]
        lines += [""]
    return "\n".join(lines) or "No host answered."


class Job(QObject):
    """Runs one Nmap call in the background so the window stays responsive."""

    done = Signal(object, float)
    failed = Signal(str)

    def run(self, scanner, target, arguments):
        def work():
            start = time.monotonic()
            try:
                result = scanner.scan(hosts=target, arguments=arguments)
            except Exception as e:
                logger.error("Scan failed: %s", e)
                self.failed.emit(str(e))
            else:
                self.done.emit(result, time.monotonic() - start)
        threading.Thread(target=work, daemon=True).start()


class NetworkScannerApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.comboBox.addItems(SCANS)
        self.hosts, self.job, self.scanner = {}, None, None
        try:
            self.scanner = nmap.PortScanner()
        except nmap.PortScannerError as e:
            logger.error("Nmap not available: %s", e)
            self.status.setText("Nmap was not found. Install it, then restart this app.")
            for button in (self.Analyse, self.start_scan):
                button.setEnabled(False)

        self.Analyse.clicked.connect(self.discover)
        self.discovery_target.returnPressed.connect(self.Analyse.click)
        self.Refresh.clicked.connect(self.clear)
        self.start_scan.clicked.connect(self.scan)
        self.scan_target.returnPressed.connect(self.start_scan.click)
        self.exportButton.clicked.connect(self.export)
        self.exitButton.clicked.connect(self.close)
        self.address_map.host_clicked.connect(self.show_host)
        self.host_table.cellDoubleClicked.connect(lambda row, _: self.show_host(self.host_table.item(row, 0).text()))

    def start(self, target, arguments, message, on_done):
        """Start a background Nmap call. One at a time."""
        if self.job or not self.scanner:
            return
        self.job = Job()
        self.job.done.connect(lambda result, seconds: self.finish(f"Finished in {seconds:.1f} s", on_done, result))
        self.job.failed.connect(lambda error: self.finish("The scan failed", self.show_error, error))
        self.status.setText(message)
        for button in (self.Analyse, self.start_scan):
            button.setEnabled(False)
        self.job.run(self.scanner, target, arguments)

    def finish(self, message, callback, value):
        self.job = None
        self.status.setText(message)
        for button in (self.Analyse, self.start_scan):
            button.setEnabled(True)
        callback(value)

    def show_error(self, error):
        QMessageBox.critical(self, "Scan failed", error)

    def discover(self):
        try:
            network = ip_network(self.discovery_target.text().strip(), strict=False)
        except ValueError:
            QMessageBox.warning(self, "Check the network", "Enter an address and prefix, for example 192.168.1.0/24.")
            return

        def show(result):
            hosts = hosts_from(result)
            self.hosts = {h["ip"]: h for h in hosts}
            found = f"{len(hosts)} of {network.num_addresses} addresses answered on {network}"
            lines = [found, ""] + [f"{h['ip']:<18}{h['mac'] or '-':<20}{h['hostname'] or h['vendor']}".rstrip() for h in hosts]
            self.discovery_output.setPlainText("\n".join(lines))
            self.dashboard_hint.setText(f"{found}. Select a filled square to identify the host" if hosts else found)
            self.address_map.set_network(network, self.hosts)
            self.host_table.setRowCount(len(hosts))
            for row, h in enumerate(hosts):
                for column, key in enumerate(("ip", "hostname", "mac", "vendor")):
                    self.host_table.setItem(row, column, QTableWidgetItem(h[key] or "Unknown"))

        self.start(str(network), DISCOVERY[self.discovery_type.currentText()], f"Looking for hosts on {network}", show)

    def scan(self):
        try:
            target = str(ip_address(self.scan_target.text().strip()))
        except ValueError:
            QMessageBox.warning(self, "Check the address", "Enter one address, for example 192.168.1.10.")
            return
        name = self.comboBox.currentText()
        header = f"{name} of {target}, {time.strftime('%Y-%m-%d %H:%M')}\n\n"
        self.start(target, SCANS[name], f"{name} running on {target}",
                   lambda result: self.scan_output.setPlainText(header + scan_report(result)))

    def show_host(self, address):
        def show(result):
            matches = result.get("scan", {}).get(address, {}).get("osmatch", [])
            best = max(matches, key=lambda m: int(m.get("accuracy", 0)), default=None)
            system = f"{best['name']} ({best['accuracy']}% match)" if best else "Unknown"
            mac = self.hosts.get(address, {}).get("mac") or "Unknown"
            QMessageBox.information(self, address, f"MAC address: {mac}\nOperating system: {system}")

        self.start(address, "-O --osscan-guess -T4", f"Identifying {address}", show)

    def clear(self):
        self.discovery_target.clear()
        self.discovery_output.clear()
        self.hosts = {}
        self.address_map.set_network(None, [])
        self.host_table.setRowCount(0)
        self.dashboard_hint.setText("Run a host discovery to fill this page")

    def export(self):
        path, _ = QFileDialog.getSaveFileName(self, "Export results", "scan-results.txt", "Text files (*.txt)")
        if not path:
            return
        text = f"Host discovery\n{self.discovery_output.toPlainText()}\n\nScan\n{self.scan_output.toPlainText()}\n"
        try:
            with open(path, "w", encoding="utf-8") as file:
                file.write(text)
        except OSError as e:
            QMessageBox.critical(self, "Export failed", str(e))
        else:
            self.status.setText("Results exported")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NetworkScannerApp()
    window.show()
    sys.exit(app.exec())
