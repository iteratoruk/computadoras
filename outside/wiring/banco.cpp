/*
    banco: the factory node as Peter drew it, on the room's bench. Outside the seal.

    This file is the wiring round the processor, written here from the sheets
    under inside/node. Where a sheet and the rehearsal (nodo.cpp) differ, the
    sheet wins. The processor is MAME's mcs40 core, pinned and unmodified. The
    teleprinter is MAME's null modem, also unmodified.

    Clock   Sheet 1. A 5 MHz crystal divided by eight: 625 kHz. One machine
            cycle is 12.8 microseconds. One bit at 50 baud is 1,562.5 cycles.
    Store   Sheets 2 and 5. Four PROM sockets at 000 to 3FF. An empty socket
            reads as 00, and so does a chip number above 3.
    RAM     Sheet 5. Four seats: U17 and U18 on CM-RAM0, U19 and U20 on
            CM-RAM1. U17 and U19 have P0 at VSS, U18 and U20 at VDD. A 4002-1
            is chip 0 or 1 by its P0, and a 4002-2 is chip 2 or 3. Which kind
            sits in each seat is set from outside. A chip that is not there
            reads as 1111: nothing drives the bus, and sheet 2 pulls it down.
    Loop    Sheet 3. Her keyboard, her printer and the node's key are in one
            loop. The loop is at mark only while both the keyboard contact
            and the key are closed. Her printer prints what is in the loop,
            her own typing included. TEST is 1 while the loop is at space, so
            the node hears its own sending. With no teleprinter the loop is
            open. The key is bit 0 of the port of U17. A 1 opens it. Reset
            closes it.

    Probes  Not on any sheet: the room's oscilloscope. Six points are written
            to MAME's log when they change, with the time, and only if the
            room asked for a log: TEST at the 4004, the loop at the
            terminals, and the four pins of the port of U17. There are no
            volts here, only levels.

    Not here: the clock drivers, the bus logic, the supplies and the reset as
    parts. The board is taken as given.
*/

#include "emu.h"

#include "bus/rs232/null_modem.h"
#include "bus/rs232/rs232.h"
#include "cpu/mcs40/mcs40.h"

#include <memory>


namespace {

class banco_state : public driver_device
{
public:
	banco_state(const machine_config &mconfig, device_type type, const char *tag)
		: driver_device(mconfig, type, tag)
		, m_cpu(*this, "cpu")
		, m_line(*this, "line")
		, m_seats(*this, "SEATS")
	{
	}

	void banco(machine_config &config);

	DECLARE_INPUT_CHANGED_MEMBER(hand_switch_moved);

protected:
	virtual void machine_start() override ATTR_COLD;
	virtual void machine_reset() override ATTR_COLD;

private:
	static constexpr unsigned SEATS = 4;

	void store(address_map &map) ATTR_COLD;
	void ram_characters(address_map &map) ATTR_COLD;
	void ram_status(address_map &map) ATTR_COLD;
	void ram_ports(address_map &map) ATTR_COLD;

	void key_w(u8 data);
	void keyboard_w(int state);
	void loop_changed();

	enum : unsigned { TEST, THE_LOOP, U17_O0, U17_O1, U17_O2, U17_O3, PROBES };
	void probe(unsigned point, int level);

	required_device<i4004_cpu_device> m_cpu;
	required_device<rs232_port_device> m_line;
	required_ioport m_seats;

	std::unique_ptr<u8[]> m_characters[SEATS];
	std::unique_ptr<u8[]> m_status[SEATS];
	bool m_key_closed = true;
	bool m_keyboard_closed = false;
	bool m_to_the_line_terminals = false;
	int m_probed[PROBES] = { -1, -1, -1, -1, -1, -1 };
};


void banco_state::store(address_map &map)
{
	map.unmap_value_low();
	map(0x000, 0x3ff).rom().region("proms", 0);
}

void banco_state::ram_characters(address_map &map)
{
	map.unmap_value_high();
}

void banco_state::ram_status(address_map &map)
{
	map.unmap_value_high();
}

void banco_state::ram_ports(address_map &map)
{
	map.unmap_value_high();
}

void banco_state::key_w(u8 data)
{
	m_key_closed = !BIT(data, 0);
	for (unsigned pin = 0; pin < 4; pin++)
		probe(U17_O0 + pin, BIT(data, pin));
	loop_changed();
}

void banco_state::keyboard_w(int state)
{
	m_keyboard_closed = state;
	loop_changed();
}

INPUT_CHANGED_MEMBER(banco_state::hand_switch_moved)
{
	m_to_the_line_terminals = newval;
	loop_changed();
}

void banco_state::loop_changed()
{
	// sheet 3: S2 the other way puts two terminals in the loop, and nothing is on them
	const bool mark = m_key_closed && m_keyboard_closed && !m_to_the_line_terminals;
	// the serial port's own sense is 1 for mark
	m_line->write_txd(mark ? 1 : 0);
	m_cpu->set_input_line(I4004_TEST_LINE, mark ? CLEAR_LINE : ASSERT_LINE);
	probe(THE_LOOP, mark ? 1 : 0);
	probe(TEST, mark ? 0 : 1);
}

void banco_state::probe(unsigned point, int level)
{
	static const char *const points[PROBES] = { "TEST", "the loop", "U17 O0", "U17 O1", "U17 O2", "U17 O3" };
	if (m_probed[point] == level)
		return;
	m_probed[point] = level;
	logerror("probe: %s: %d at %s\n", points[point], level, machine().time().as_string(9));
}

void banco_state::machine_start()
{
	for (unsigned seat = 0; seat < SEATS; seat++)
	{
		m_characters[seat] = std::make_unique<u8[]>(0x40);
		m_status[seat] = std::make_unique<u8[]>(0x10);
	}
}

void banco_state::machine_reset()
{
	// seat the RAM chips as the settings say: the settings are read by now
	address_space &characters = m_cpu->space(i4004_cpu_device::AS_RAM_MEMORY);
	address_space &status = m_cpu->space(i4004_cpu_device::AS_RAM_STATUS);
	address_space &ports = m_cpu->space(i4004_cpu_device::AS_RAM_PORTS);
	characters.unmap_readwrite(0x000, 0x7ff);
	status.unmap_readwrite(0x000, 0x1ff);
	ports.unmap_readwrite(0x00, 0x1f);

	const ioport_value seated = m_seats->read();
	for (unsigned seat = 0; seat < SEATS; seat++)
	{
		const unsigned kind = (seated >> (seat * 2)) & 3;
		if (kind > 1)
			continue; // the seat is empty
		const unsigned cm_line = seat / 2;
		const unsigned chip = (kind ? 2 : 0) + (seat % 2);
		const offs_t first_character = (cm_line << 8) | (chip << 6);
		const offs_t first_status = (cm_line << 6) | (chip << 4);
		const offs_t port = (cm_line << 2) | chip;
		characters.install_ram(first_character, first_character + 0x3f, m_characters[seat].get());
		status.install_ram(first_status, first_status + 0x0f, m_status[seat].get());
		if (seat == 0)
			ports.install_write_handler(port, port, write8smo_delegate(*this, FUNC(banco_state::key_w)));
		else
			ports.nop_write(port, port); // sheet 5: to a row of posts, not used
	}

	key_w(0);
}


void bench_line_devices(device_slot_interface &device)
{
	device.option_add("teleprinter", NULL_MODEM);
}

DEVICE_INPUT_DEFAULTS_START(bench_teleprinter)
	DEVICE_INPUT_DEFAULTS("RS232_TXBAUD",   0x00ff, RS232_BAUD_50)
	DEVICE_INPUT_DEFAULTS("RS232_RXBAUD",   0x00ff, RS232_BAUD_50)
	DEVICE_INPUT_DEFAULTS("RS232_DATABITS", 0x00ff, RS232_DATABITS_5)
	DEVICE_INPUT_DEFAULTS("RS232_PARITY",   0x00ff, RS232_PARITY_NONE)
	DEVICE_INPUT_DEFAULTS("RS232_STOPBITS", 0x00ff, RS232_STOPBITS_1_5)
DEVICE_INPUT_DEFAULTS_END


void banco_state::banco(machine_config &config)
{
	I4004(config, m_cpu, 5_MHz_XTAL / 8);
	m_cpu->set_rom_map(&banco_state::store);
	m_cpu->set_ram_memory_map(&banco_state::ram_characters);
	m_cpu->set_ram_status_map(&banco_state::ram_status);
	m_cpu->set_ram_ports_map(&banco_state::ram_ports);

	RS232_PORT(config, m_line, bench_line_devices, "teleprinter");
	m_line->set_option_device_input_defaults("teleprinter", DEVICE_INPUT_DEFAULTS_NAME(bench_teleprinter));
	m_line->rxd_handler().set(FUNC(banco_state::keyboard_w));
}


INPUT_PORTS_START(banco)
	PORT_START("SEATS")
	PORT_CONFNAME(0x03, 0x00, "U17, on CM-RAM0, P0 at VSS")
	PORT_CONFSETTING(0x00, "4002-1")
	PORT_CONFSETTING(0x01, "4002-2")
	PORT_CONFSETTING(0x02, "empty")
	PORT_CONFNAME(0x0c, 0x00, "U18, on CM-RAM0, P0 at VDD")
	PORT_CONFSETTING(0x00, "4002-1")
	PORT_CONFSETTING(0x04, "4002-2")
	PORT_CONFSETTING(0x08, "empty")
	PORT_CONFNAME(0x30, 0x00, "U19, on CM-RAM1, P0 at VSS")
	PORT_CONFSETTING(0x00, "4002-1")
	PORT_CONFSETTING(0x10, "4002-2")
	PORT_CONFSETTING(0x20, "empty")
	PORT_CONFNAME(0xc0, 0x00, "U20, on CM-RAM1, P0 at VDD")
	PORT_CONFSETTING(0x00, "4002-1")
	PORT_CONFSETTING(0x40, "4002-2")
	PORT_CONFSETTING(0x80, "empty")

	PORT_START("S2")
	PORT_BIT(0x01, IP_ACTIVE_HIGH, IPT_OTHER) PORT_NAME("S2 to the line terminals") PORT_CHANGED_MEMBER(DEVICE_SELF, FUNC(banco_state::hand_switch_moved), 0)
INPUT_PORTS_END


ROM_START(banco)
	ROM_REGION(0x400, "proms", ROMREGION_ERASE00)
	ROM_LOAD("prom0.bin", 0x000, 0x100, NO_DUMP)
	ROM_LOAD("prom1.bin", 0x100, 0x100, NO_DUMP)
	ROM_LOAD("prom2.bin", 0x200, 0x100, NO_DUMP)
	ROM_LOAD("prom3.bin", 0x300, 0x100, NO_DUMP)
ROM_END

} // anonymous namespace


//    YEAR  NAME   PARENT COMPAT MACHINE INPUT  CLASS        INIT        COMPANY         FULLNAME                               FLAGS
COMP( 1971, banco, 0,     0,     banco,  banco, banco_state, empty_init, "computadoras", "Factory node, as on Peter's sheets", MACHINE_NO_SOUND_HW )
